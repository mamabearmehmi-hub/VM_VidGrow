"""
Stage 1: Enrich
Extract invoice data (vendor, items, prices) using Claude vision
Normalize item names (fuzzy matching)
Enrich with reference data
"""

import json
import re
from typing import List, Dict, Any
from difflib import SequenceMatcher
from datetime import datetime


class EnrichStage:
    """Extract + normalize invoice data."""

    def __init__(self, config: Dict[str, Any], master_items: Dict, vendor_catalog: Dict):
        self.config = config
        self.master_items = {item["name"]: item for item in master_items["items"]}
        self.vendor_aliases = {}
        for vendor in vendor_catalog["vendors"]:
            for alias in vendor["aliases"]:
                self.vendor_aliases[alias.lower()] = vendor["canonical_name"]

    def process(self, documents: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Enrich documents with extracted data."""
        enriched = []
        errors = []

        for doc in documents:
            try:
                # Extract invoice data (Stage 1a)
                extracted = self._extract_invoice_data(doc)
                if not extracted:
                    errors.append(f"Extraction failed: {doc['file_name']}")
                    continue

                # Normalize vendor name (Stage 1b)
                extracted["vendor_canonical"] = self._normalize_vendor(extracted.get("vendor", "Unknown"))

                # Normalize item names (Stage 1c)
                for item in extracted.get("items", []):
                    match = self._normalize_item(item["name"])
                    item["canonical_name"] = match["canonical_name"] if match else item["name"]
                    item["canonical_id"] = match["id"] if match else None
                    item["match_confidence"] = match["confidence"] if match else 0.0
                    item["needs_human_review"] = match["confidence"] < 0.8 if match else True

                enriched.append({
                    **doc,
                    "extracted_data": extracted,
                    "enrichment_timestamp": datetime.now().isoformat(),
                    "enrichment_success": True,
                })

            except Exception as e:
                errors.append(f"Enrichment error in {doc['file_name']}: {str(e)}")

        return {
            "success": len(enriched) > 0,
            "documents": enriched,
            "processed_count": len(enriched),
            "error_count": len(errors),
            "errors": errors,
        }

    def _extract_invoice_data(self, doc: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract structured invoice data from file.
        In demo mode: return mock data.
        In production: call Claude vision API.
        """

        # Mock extraction (demo mode)
        # In production, call Claude API with vision model
        mock_data = {
            "vendor": "Chilled Foods Ltd",
            "invoice_date": "2026-04-15",
            "invoice_number": "INV-20260415-001",
            "items": [
                {
                    "name": "Chicken Breast",
                    "quantity": 10,
                    "unit": "lbs",
                    "unit_price": 8.50,
                    "total_price": 85.00,
                },
                {
                    "name": "Lettuce Ice",  # Will be normalized to "Lettuce, Iceberg"
                    "quantity": 5,
                    "unit": "head",
                    "unit_price": 1.20,
                    "total_price": 6.00,
                },
                {
                    "name": "Cheese Cheddar",  # Will be normalized to "Cheese, Cheddar"
                    "quantity": 3,
                    "unit": "lbs",
                    "unit_price": 6.80,
                    "total_price": 20.40,
                },
            ],
            "total_amount": 111.40,
            "currency": "GBP",
        }

        return mock_data

    def _normalize_vendor(self, vendor_name: str) -> str:
        """Normalize vendor name using alias lookup."""
        key = vendor_name.lower().strip()
        if key in self.vendor_aliases:
            return self.vendor_aliases[key]
        return vendor_name

    def _normalize_item(self, item_name: str) -> Dict[str, Any]:
        """
        Normalize item name to canonical.
        Fuzzy match against master items list.
        Return: {canonical_name, id, confidence}
        """
        item_name = item_name.lower().strip()

        # Exact match first
        for canonical, item_data in self.master_items.items():
            if canonical.lower() == item_name:
                return {
                    "canonical_name": canonical,
                    "id": item_data["id"],
                    "confidence": 1.0,
                }

        # Fuzzy match
        best_match = None
        best_score = 0.0

        for canonical, item_data in self.master_items.items():
            score = SequenceMatcher(None, item_name, canonical.lower()).ratio()
            if score > best_score:
                best_score = score
                best_match = {
                    "canonical_name": canonical,
                    "id": item_data["id"],
                    "confidence": score,
                }

        # Return if >0.7 confidence, else None
        threshold = self.config["validation"]["company_similarity_threshold"]
        if best_match and best_score >= threshold:
            return best_match

        return None
