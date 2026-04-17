"""
Google Sheets Writer
Append invoice data to Google Sheets (production)
"""

import os
from typing import List, Dict, Any
from dotenv import load_dotenv

load_dotenv()


class GoogleSheetsWriter:
    """Append invoice data to Google Sheets."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.credentials_path = os.getenv("GOOGLE_DRIVE_CREDENTIALS")
        self.spreadsheet_id = os.getenv("GOOGLE_SHEETS_SPREADSHEET_ID")
        self.service = None

        if self.credentials_path:
            self._authenticate()

    def _authenticate(self):
        """Authenticate with Google Sheets API."""
        try:
            from google.oauth2 import service_account
            from googleapiclient.discovery import build

            credentials = service_account.Credentials.from_service_account_file(
                self.credentials_path,
                scopes=["https://www.googleapis.com/auth/spreadsheets"]
            )
            self.service = build("sheets", "v4", credentials=credentials)
            print("[Google Sheets Writer] Authenticated ✓")
        except Exception as e:
            print(f"[Error] Google Sheets authentication failed: {e}")

    def append_rows(self, sheet_name: str, rows: List[Dict[str, Any]]) -> bool:
        """Append rows to sheet."""
        if not self.service or not self.spreadsheet_id:
            print("[Warning] Google Sheets not connected. Data saved to data/invoice_data.json instead.")
            return False

        try:
            # Convert dict rows to list format
            headers = ["date", "invoice_number", "vendor", "item", "item_id", "quantity", "unit", "unit_price", "total_price", "extracted_at", "quality_score", "approval_status"]
            values = []
            for row in rows:
                values.append([row.get(h, "") for h in headers])

            body = {"values": values}

            result = self.service.spreadsheets().values().append(
                spreadsheetId=self.spreadsheet_id,
                range=f"'{sheet_name}'!A1",
                valueInputOption="USER_ENTERED",
                body=body
            ).execute()

            print(f"[Google Sheets] Appended {len(rows)} rows")
            return True

        except Exception as e:
            print(f"[Error] Append failed: {e}")
            return False

    def get_historical_data(self, sheet_name: str) -> List[Dict[str, Any]]:
        """Fetch historical data from sheet (for anomaly detection)."""
        if not self.service or not self.spreadsheet_id:
            return []

        try:
            result = self.service.spreadsheets().values().get(
                spreadsheetId=self.spreadsheet_id,
                range=f"'{sheet_name}'!A:L"
            ).execute()

            rows = result.get("values", [])
            if len(rows) <= 1:
                return []

            headers = rows[0]
            data = []
            for row in rows[1:]:
                data.append(dict(zip(headers, row)))

            return data

        except Exception as e:
            print(f"[Error] Fetch failed: {e}")
            return []
