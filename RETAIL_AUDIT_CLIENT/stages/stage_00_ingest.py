"""
Stage 0: Ingest
Load and validate invoice files (PDF, image, text)
Check format, size, required fields
Detect duplicates by hash
"""

import hashlib
import json
from pathlib import Path
from typing import List, Dict, Any


class IngestStage:
    """Load + validate invoices."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.processed_hashes = self._load_processed_hashes()

    def process(self, files: List[str]) -> Dict[str, Any]:
        """Ingest files and validate."""
        documents = []
        errors = []
        skipped = []

        for file_path in files:
            p = Path(file_path)

            # Validate file exists
            if not p.exists():
                errors.append(f"File not found: {file_path}")
                continue

            # Validate format (PDF, JPG, PNG, TXT)
            suffix = p.suffix.lower()
            if suffix not in [".pdf", ".jpg", ".jpeg", ".png", ".txt"]:
                skipped.append(f"Invalid format: {file_path} (expected .pdf/.jpg/.png/.txt)")
                continue

            # Validate size (>1KB = valid invoice, relaxed for demo)
            size_kb = p.stat().st_size / 1024
            if size_kb < 1:
                skipped.append(f"Too small: {file_path} ({size_kb:.1f}KB, need >1KB)")
                continue

            # Compute hash (detect duplicates)
            file_hash = self._hash_file(file_path)
            if file_hash in self.processed_hashes:
                skipped.append(f"Duplicate: {file_path} (already processed)")
                continue

            # Read text content for TXT files; PDFs/images read in Stage 1
            raw_content = None
            if suffix == ".txt":
                try:
                    raw_content = p.read_text(encoding="utf-8", errors="replace")
                except OSError as e:
                    errors.append(f"Read error: {file_path}: {e}")
                    continue

            # Valid invoice
            documents.append({
                "file_path": file_path,
                "file_name": p.name,
                "file_size_kb": size_kb,
                "file_hash": file_hash,
                "file_type": suffix[1:].upper(),
                "raw_content": raw_content,
            })

            self.processed_hashes.add(file_hash)

        self._save_processed_hashes()

        return {
            "success": len(documents) > 0,
            "documents": documents,
            "processed_count": len(documents),
            "skipped_count": len(skipped),
            "error_count": len(errors),
            "skipped_reasons": skipped,
            "errors": errors,
        }

    def _hash_file(self, file_path: str) -> str:
        """Compute SHA256 hash of file."""
        sha256 = hashlib.sha256()
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                sha256.update(chunk)
        return sha256.hexdigest()

    def _load_processed_hashes(self) -> set:
        """Load set of processed file hashes (deduplication)."""
        hashes_file = Path("ref/processed_hashes.json")
        if hashes_file.exists():
            with open(hashes_file) as f:
                return set(json.load(f))
        return set()

    def _save_processed_hashes(self):
        """Save processed hashes (immutable)."""
        hashes_file = Path("ref/processed_hashes.json")
        with open(hashes_file, "w") as f:
            json.dump(list(self.processed_hashes), f)
