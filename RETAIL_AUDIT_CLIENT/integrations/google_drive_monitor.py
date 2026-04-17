"""
Google Drive Monitor
Watch folder for new invoices, queue for processing
"""

import os
import json
from typing import List, Dict, Any
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


class GoogleDriveMonitor:
    """Monitor Google Drive folder for invoices (production)."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.credentials_path = os.getenv("GOOGLE_DRIVE_CREDENTIALS")
        self.service = None

        if self.credentials_path:
            self._authenticate()

    def _authenticate(self):
        """Authenticate with Google Drive API."""
        try:
            from google.oauth2 import service_account
            from googleapiclient.discovery import build

            credentials = service_account.Credentials.from_service_account_file(
                self.credentials_path,
                scopes=["https://www.googleapis.com/auth/drive"]
            )
            self.service = build("drive", "v3", credentials=credentials)
            print("[Google Drive Monitor] Authenticated ✓")
        except Exception as e:
            print(f"[Error] Google Drive authentication failed: {e}")
            print("Run: cp .env.example .env && fill in GOOGLE_DRIVE_CREDENTIALS")

    def list_new_invoices(self, folder_name: str) -> List[Dict[str, Any]]:
        """List new invoices in folder."""
        if not self.service:
            print("[Warning] Google Drive not connected. Run setup first.")
            return []

        try:
            # Find folder by name
            query = f"name='{folder_name}' and mimeType='application/vnd.google-apps.folder'"
            results = self.service.files().list(q=query, spaces="drive", pageSize=1).execute()

            if not results.get("files"):
                print(f"[Warning] Folder not found: {folder_name}")
                return []

            folder_id = results["files"][0]["id"]

            # List files in folder
            query = f"'{folder_id}' in parents and trashed=false and mimeType in ('application/pdf', 'image/jpeg', 'image/png')"
            results = self.service.files().list(q=query, pageSize=100).execute()

            return results.get("files", [])

        except Exception as e:
            print(f"[Error] Failed to list invoices: {e}")
            return []

    def download_file(self, file_id: str, local_path: str) -> bool:
        """Download file from Google Drive."""
        if not self.service:
            return False

        try:
            from googleapiclient.http import MediaIoBaseDownload
            import io

            request = self.service.files().get_media(fileId=file_id)
            file_handle = io.FileIO(local_path, "wb")
            downloader = MediaIoBaseDownload(file_handle, request)

            done = False
            while done is False:
                status, done = downloader.next_chunk()
            file_handle.close()

            return True
        except Exception as e:
            print(f"[Error] Download failed: {e}")
            return False

    def move_file_to_processed(self, file_id: str, processed_folder_id: str) -> bool:
        """Move file to processed folder."""
        if not self.service:
            return False

        try:
            self.service.files().update(fileId=file_id, addParents=processed_folder_id).execute()
            return True
        except Exception as e:
            print(f"[Error] Move failed: {e}")
            return False
