"""
Stage 3: Report
Append to Google Sheets (or demo JSON)
Generate analytics + summary email
Create audit trail
"""

import json
from typing import List, Dict, Any
from pathlib import Path
from datetime import datetime


class ReportStage:
    """Report + storage stage."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.data_dir = Path("data")
        self.data_dir.mkdir(exist_ok=True)

    def process(self, documents: List[Dict[str, Any]], config: Dict[str, Any], demo_mode: bool = False) -> Dict[str, Any]:
        """Generate reports + store data."""

        # Stage 3a: Flatten to reportable format
        flattened_rows = self._flatten_for_storage(documents)

        # Stage 3b: Append to storage (Sheets in prod, JSON in demo)
        if demo_mode:
            storage_result = self._append_to_demo_storage(flattened_rows)
        else:
            storage_result = self._append_to_google_sheets(flattened_rows)

        # Stage 3c: Generate analytics
        analytics = self._generate_analytics(flattened_rows)

        # Stage 3d: Generate summary
        summary = self._generate_summary(documents, flattened_rows, analytics)

        return {
            "success": True,
            "storage_result": storage_result,
            "analytics": analytics,
            "summary": summary,
            "rows_processed": len(flattened_rows),
            "report_timestamp": datetime.now().isoformat(),
        }

    def _flatten_for_storage(self, documents: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Convert nested document structure to flat rows for Sheets."""
        rows = []

        for doc in documents:
            extracted = doc.get("extracted_data", {})
            for item in extracted.get("items", []):
                row = {
                    "date": extracted.get("invoice_date", ""),
                    "invoice_number": extracted.get("invoice_number", ""),
                    "vendor": extracted.get("vendor_canonical", extracted.get("vendor", "")),
                    "item": item.get("canonical_name", item.get("name", "")),
                    "item_id": item.get("canonical_id", ""),
                    "quantity": item.get("quantity", 0),
                    "unit": item.get("unit", ""),
                    "unit_price": item.get("unit_price", 0),
                    "total_price": item.get("total_price", 0),
                    "extracted_at": doc.get("enrichment_timestamp", ""),
                    "quality_score": doc.get("quality_score", 0),
                    "approval_status": doc.get("approval_status", "pending"),
                    "invoice_hash": doc.get("invoice_hash", ""),
                }
                rows.append(row)

        return rows

    def _append_to_demo_storage(self, rows: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Append rows to demo JSON file (offline mode)."""
        data_file = self.data_dir / "invoice_data.json"

        existing = []
        if data_file.exists():
            with open(data_file) as f:
                existing = json.load(f)

        existing.extend(rows)

        with open(data_file, "w") as f:
            json.dump(existing, f, indent=2)

        return {
            "success": True,
            "storage_type": "json",
            "file": str(data_file),
            "rows_appended": len(rows),
            "total_rows": len(existing),
        }

    def _append_to_google_sheets(self, rows: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Append rows to Google Sheets.
        In production: call Google Sheets API.
        For now: placeholder.
        """
        # TODO: Implement Google Sheets API integration
        # For demo, use JSON storage
        return {
            "success": False,
            "note": "Google Sheets integration requires credentials setup",
            "instruction": "Set GOOGLE_SHEETS_CREDENTIALS in environment variables",
        }

    def _generate_analytics(self, rows: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate cost analytics."""
        if not rows:
            return {}

        # Group by item
        by_item = {}
        by_vendor = {}

        for row in rows:
            item = row.get("item", "Unknown")
            vendor = row.get("vendor", "Unknown")
            unit_price = row.get("unit_price", 0)
            quantity = row.get("quantity", 0)

            if item not in by_item:
                by_item[item] = {"prices": [], "quantities": []}
            by_item[item]["prices"].append(unit_price)
            by_item[item]["quantities"].append(quantity)

            if vendor not in by_vendor:
                by_vendor[vendor] = {"items": []}
            by_vendor[vendor]["items"].append(item)

        # Calculate stats
        analytics = {
            "total_items_processed": len(rows),
            "unique_items": len(by_item),
            "unique_vendors": len(by_vendor),
            "item_stats": {
                item: {
                    "avg_price": sum(prices) / len(prices),
                    "min_price": min(prices),
                    "max_price": max(prices),
                    "total_quantity": sum(by_item[item]["quantities"]),
                }
                for item, data in by_item.items()
                for prices in [data["prices"]]
            },
        }

        return analytics

    def _generate_summary(
        self, documents: List[Dict], rows: List[Dict], analytics: Dict
    ) -> Dict[str, Any]:
        """Generate executive summary."""
        total_amount = sum(row.get("total_price", 0) for row in rows)
        approved = len([d for d in documents if d.get("approval_status") == "approve"])
        requires_review = len([d for d in documents if d.get("approval_status") == "review"])

        summary = {
            "period": datetime.now().strftime("%Y-%m-%d"),
            "invoices_processed": len(documents),
            "approved": approved,
            "requires_review": requires_review,
            "total_invoice_amount": f"£{total_amount:.2f}",
            "unique_items": analytics.get("unique_items", 0),
            "unique_vendors": analytics.get("unique_vendors", 0),
            "top_items_by_spend": self._get_top_items(rows, limit=5),
            "price_alerts": self._get_price_alerts(documents),
            "next_action": "Review flagged invoices in data/invoice_data.json" if requires_review > 0 else "All clear",
        }

        return summary

    def _get_top_items(self, rows: List[Dict], limit: int = 5) -> List[Dict]:
        """Get top items by total spend."""
        by_item = {}
        for row in rows:
            item = row.get("item")
            total = row.get("total_price", 0)
            if item not in by_item:
                by_item[item] = 0
            by_item[item] += total

        sorted_items = sorted(by_item.items(), key=lambda x: x[1], reverse=True)
        return [{"item": item, "total_spend": f"£{spend:.2f}"} for item, spend in sorted_items[:limit]]

    def _get_price_alerts(self, documents: List[Dict]) -> List[str]:
        """Extract price anomalies as alerts."""
        alerts = []
        for doc in documents:
            for anomaly in doc.get("anomalies", []):
                if anomaly.get("type") == "price_anomaly":
                    alerts.append(
                        f"{anomaly['item']}: {anomaly['change_percent']} (was £{anomaly['historical_avg']:.2f}, now £{anomaly['current_price']:.2f})"
                    )
        return alerts[:5]  # Top 5 alerts
