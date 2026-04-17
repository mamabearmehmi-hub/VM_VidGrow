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
        Demo mode: return mock data from file content.
        Production: call Claude API with document/vision.

        Args:
            doc: Ingest stage output dict with file_path, file_name, content keys
        Returns:
            Extracted invoice dict with vendor, invoice_date, items, total_amount
        """
        import os

        # Use raw_content from ingest stage if available (TXT files)
        if doc.get("raw_content"):
            return self._parse_text_invoice(doc["raw_content"], doc["file_name"])

        # Production mode — call Claude API
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key or api_key == "your-api-key-here":
            print(f"  [Warning] ANTHROPIC_API_KEY not set. Falling back to text parse.")
            return self._parse_text_invoice(doc.get("raw_content", ""), doc["file_name"])

        return self._extract_via_claude(doc, api_key)

    def _parse_text_invoice(self, content: str, file_name: str) -> Dict[str, Any]:
        """
        Parse plain text invoice using line-by-line parsing.
        Handles column-aligned table format (spaces between fields).
        """
        import re

        lines = content.strip().split("\n") if content else []

        vendor = "Unknown Vendor"
        invoice_date = datetime.now().strftime("%Y-%m-%d")
        invoice_number = f"INV-{datetime.now().strftime('%Y%m%d')}-001"
        items = []
        total_amount = 0.0

        # Extract vendor — first non-empty, non-separator line
        for line in lines[:5]:
            stripped = line.strip()
            if stripped and not all(c in "=-─" for c in stripped) and stripped != "Invoice Details":
                vendor = stripped
                break

        # Extract date (handles: Invoice Date: 2026-04-15)
        date_match = re.search(r"(?:Invoice\s+)?Date[:\s]+(\d{4}-\d{2}-\d{2}|\d{2}/\d{2}/\d{4})", content)
        if date_match:
            invoice_date = date_match.group(1)

        # Extract invoice number
        inv_match = re.search(r"Invoice\s+(?:Number|No\.?|Num)[:\s]+([A-Z0-9\-]+)", content)
        if inv_match:
            invoice_number = inv_match.group(1)

        # Extract TOTAL (grand total line, not subtotal)
        total_match = re.search(r"^TOTAL[:\s]+[£$]?(\d+\.?\d*)", content, re.IGNORECASE | re.MULTILINE)
        if total_match:
            total_amount = float(total_match.group(1))

        # Parse items section — between ITEMS header and TOTALS header
        # Line format: "Name          Qty   Unit   £UnitPrice   £Total"
        in_items = False
        skip_header = False

        # Pattern for a data line: starts with alpha, has numbers with £ signs
        # e.g. "Chicken Breast             10    lbs       £8.50        £85.00"
        item_line_pattern = re.compile(
            r"^([A-Za-z][A-Za-z\s,]+?)\s{2,}"   # item name (2+ spaces separator)
            r"(\d+\.?\d*)\s+"                     # quantity
            r"([a-zA-Z]+)\s+"                     # unit
            r"[£$](\d+\.?\d*)\s+"                 # unit price
            r"[£$](\d+\.?\d*)"                    # total price
        )

        for line in lines:
            stripped = line.strip()

            # Detect ITEMS section start
            if re.match(r"^ITEMS\s*$", stripped, re.IGNORECASE):
                in_items = True
                skip_header = True  # next non-separator line is column header
                continue

            # Detect end of items section
            if in_items and re.match(r"^TOTALS?\s*$", stripped, re.IGNORECASE):
                in_items = False
                continue

            if not in_items:
                continue

            # Skip separator lines (===, ───, etc.)
            if all(c in "=─-─ \t" for c in stripped) or not stripped:
                continue

            # Skip column header line ("Description  Qty  Unit  Unit Price  Total")
            if skip_header and re.search(r"\b(Description|Qty|Unit|Price)\b", stripped, re.IGNORECASE):
                skip_header = False
                continue

            # Try to parse item line
            match = item_line_pattern.match(line)
            if match:
                name = match.group(1).strip()
                items.append({
                    "name": name,
                    "quantity": float(match.group(2)),
                    "unit": match.group(3).lower(),
                    "unit_price": float(match.group(4)),
                    "total_price": float(match.group(5)),
                })

        if not total_amount and items:
            total_amount = sum(i["total_price"] for i in items)

        return {
            "vendor": vendor,
            "invoice_date": invoice_date,
            "invoice_number": invoice_number,
            "items": items,
            "total_amount": total_amount,
            "currency": "GBP",
            "extraction_method": "text_parse",
        }

    def _extract_via_claude(self, doc: Dict[str, Any], api_key: str) -> Dict[str, Any]:
        """
        Extract invoice data using Claude API.
        Handles PDF (base64 document) and TXT (text content).
        """
        import anthropic
        import base64

        client = anthropic.Anthropic(api_key=api_key)

        prompt = """Extract all line items from this supplier invoice.

Return ONLY valid JSON in this exact schema:
{
  "vendor": "supplier company name",
  "invoice_date": "YYYY-MM-DD",
  "invoice_number": "invoice reference number",
  "items": [
    {
      "name": "item name exactly as written",
      "quantity": 0.0,
      "unit": "unit of measure (lbs/kg/each/case/head)",
      "unit_price": 0.00,
      "total_price": 0.00
    }
  ],
  "total_amount": 0.00,
  "currency": "GBP"
}

Rules:
- Extract every line item, do not skip any
- Use null for missing fields
- Normalize units: kilograms→kg, pounds→lbs, pieces→each
- total_amount is the invoice grand total
- Return ONLY the JSON, no explanation"""

        file_path = doc.get("file_path", "")
        content_list = []

        # Build message content based on file type
        if file_path.lower().endswith(".pdf"):
            with open(file_path, "rb") as f:
                pdf_data = base64.standard_b64encode(f.read()).decode("utf-8")
            content_list = [
                {"type": "text", "text": prompt},
                {
                    "type": "document",
                    "source": {
                        "type": "base64",
                        "media_type": "application/pdf",
                        "data": pdf_data,
                    },
                },
            ]
        elif file_path.lower().endswith((".jpg", ".jpeg", ".png")):
            with open(file_path, "rb") as f:
                img_data = base64.standard_b64encode(f.read()).decode("utf-8")
            ext = file_path.rsplit(".", 1)[-1].lower()
            media_type = "image/jpeg" if ext in ("jpg", "jpeg") else "image/png"
            content_list = [
                {"type": "text", "text": prompt},
                {
                    "type": "image",
                    "source": {"type": "base64", "media_type": media_type, "data": img_data},
                },
            ]
        else:
            # Plain text invoice
            text_content = doc.get("content", "")
            content_list = [{"type": "text", "text": f"{prompt}\n\nINVOICE TEXT:\n{text_content}"}]

        try:
            response = client.messages.create(
                model="claude-haiku-4-5-20251001",  # fast + cheap for extraction
                max_tokens=2048,
                messages=[{"role": "user", "content": content_list}],
            )

            raw = response.content[0].text.strip()

            # Strip markdown code blocks if present
            if raw.startswith("```"):
                raw = re.sub(r"^```(?:json)?\n?", "", raw)
                raw = re.sub(r"\n?```$", "", raw)

            extracted = json.loads(raw)
            extracted["extraction_method"] = "claude_api"
            return extracted

        except json.JSONDecodeError as e:
            print(f"  [Warning] Claude returned invalid JSON: {e}. Falling back to text parse.")
            return self._parse_text_invoice(doc.get("content", ""), doc["file_name"])
        except Exception as e:
            print(f"  [Warning] Claude API call failed: {e}. Falling back to text parse.")
            return self._parse_text_invoice(doc.get("content", ""), doc["file_name"])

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
