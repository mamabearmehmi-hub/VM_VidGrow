"""
Stage 2: Score & Validate
Deduplication (prevent double-entry)
Anomaly detection (price/quantity changes)
Quality scoring + human review queue
"""

import json
import hashlib
from typing import List, Dict, Any
from pathlib import Path
from datetime import datetime, timedelta


class ScoreStage:
    """Validate, score, and flag anomalies."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.historical_data = self._load_historical_data()
        self.duplicates_detected = []
        self.anomalies_detected = []

    def process(self, documents: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Score documents + flag anomalies."""
        scored = []
        duplicates = []

        for doc in documents:
            # Stage 2a: Deduplication
            invoice_hash = self._hash_invoice(doc["extracted_data"])
            if self._is_duplicate(invoice_hash, doc["extracted_data"]):
                duplicates.append({
                    "file_name": doc["file_name"],
                    "reason": "duplicate_invoice_detected",
                    "hash": invoice_hash,
                })
                continue

            # Stage 2b: Anomaly detection
            anomalies = self._detect_anomalies(doc["extracted_data"])

            # Stage 2c: Quality score
            quality_score = self._calculate_quality_score(doc, anomalies)

            scored_doc = {
                **doc,
                "invoice_hash": invoice_hash,
                "anomalies": anomalies,
                "quality_score": quality_score,
                "requires_human_review": quality_score > self.config["risk_scoring"]["thresholds"]["review"],
                "approval_status": self._recommend_action(quality_score),
                "scored_timestamp": datetime.now().isoformat(),
            }

            scored.append(scored_doc)

        return {
            "success": len(scored) > 0,
            "documents": scored,
            "processed_count": len(scored),
            "duplicates_detected": len(duplicates),
            "duplicate_details": duplicates,
            "anomalies_detected": len(self.anomalies_detected),
        }

    def _hash_invoice(self, extracted: Dict[str, Any]) -> str:
        """Hash invoice to detect duplicates."""
        invoice_sig = f"{extracted.get('vendor')}_{extracted.get('invoice_date')}_{extracted.get('total_amount')}"
        return hashlib.sha256(invoice_sig.encode()).hexdigest()

    def _is_duplicate(self, invoice_hash: str, extracted: Dict[str, Any]) -> bool:
        """Check if invoice already processed within 7 days."""
        invoice_date = extracted.get("invoice_date")
        if not invoice_date:
            return False

        # Check historical data for same vendor/date/amount
        date_tolerance = self.config["validation"]["date_tolerance_days"]
        for hist in self.historical_data:
            if (
                hist["vendor"] == extracted.get("vendor")
                and abs(hist["total_amount"] - extracted.get("total_amount", 0)) < 0.01
            ):
                hist_date = datetime.fromisoformat(hist["invoice_date"])
                current_date = datetime.fromisoformat(invoice_date)
                if abs((current_date - hist_date).days) <= date_tolerance:
                    return True

        return False

    def _detect_anomalies(self, extracted: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Flag price/quantity anomalies."""
        anomalies = []
        price_tolerance = self.config["risk_scoring"]["anomaly_detection"]["price_change_tolerance"]

        for item in extracted.get("items", []):
            canonical_name = item.get("canonical_name")
            if not canonical_name:
                continue

            # Look up historical average price
            hist_avg = self._get_historical_avg_price(canonical_name, extracted.get("vendor"))
            if hist_avg:
                price_change = (item.get("unit_price", 0) - hist_avg) / hist_avg
                if abs(price_change) > price_tolerance:
                    anomalies.append({
                        "type": "price_anomaly",
                        "item": canonical_name,
                        "current_price": item.get("unit_price"),
                        "historical_avg": hist_avg,
                        "change_percent": f"{price_change*100:.1f}%",
                        "severity": "high" if abs(price_change) > 0.50 else "medium",
                    })
                    self.anomalies_detected.append({
                        "file": extracted.get("vendor"),
                        "item": canonical_name,
                        "change": f"{price_change*100:.1f}%",
                    })

        return anomalies

    def _calculate_quality_score(self, doc: Dict[str, Any], anomalies: List) -> float:
        """Calculate risk score (0.0-1.0)."""
        score = 0.0

        # Deduct for human review items
        for item in doc["extracted_data"].get("items", []):
            if item.get("needs_human_review"):
                score += 0.1

        # Deduct for anomalies
        score += len(anomalies) * 0.2

        # Cap at 1.0
        return min(score, 1.0)

    def _recommend_action(self, quality_score: float) -> str:
        """Recommend action based on score."""
        if quality_score <= self.config["risk_scoring"]["thresholds"]["approve"]:
            return "approve"
        elif quality_score <= self.config["risk_scoring"]["thresholds"]["review"]:
            return "review"
        else:
            return "reject"

    def _get_historical_avg_price(self, item_name: str, vendor: str) -> float:
        """Look up historical average price for item from vendor."""
        for hist in self.historical_data:
            if hist.get("vendor") == vendor:
                for hist_item in hist.get("items", []):
                    if hist_item.get("canonical_name") == item_name:
                        return hist_item.get("unit_price")
        return None

    def _load_historical_data(self) -> List[Dict]:
        """Load historical invoice data (from previous Sheets appends)."""
        # In production, this would fetch from Google Sheets
        # For demo, return empty list
        return []
