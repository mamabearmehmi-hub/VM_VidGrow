#!/usr/bin/env python3
"""
Drive Watcher — Continuous invoice monitor
Polls Google Drive folder every N seconds.
Downloads new files → runs full pipeline → moves to Processed.

Usage:
    python watch.py                    # polls every 15 min (default)
    python watch.py --interval 60      # polls every 60 seconds
    python watch.py --once             # single scan + exit (for cron)

Run as background process:
    nohup python watch.py > logs/watch.log 2>&1 &
"""

import os
import sys
import time
import json
import argparse
import tempfile
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from main import RetailAuditClient
from integrations.google_drive_monitor import GoogleDriveMonitor

import yaml

LOGS_DIR = Path("logs")
LOGS_DIR.mkdir(exist_ok=True)

DEFAULT_INTERVAL = int(os.getenv("DRIVE_MONITOR_INTERVAL", 900))  # 15 min default


def load_config(config_path: str = "config/retail-rules.yaml") -> dict:
    with open(config_path) as f:
        return yaml.safe_load(f)


def scan_and_process(monitor: GoogleDriveMonitor, client: RetailAuditClient, config: dict) -> dict:
    """
    Single scan: check Drive → download new files → run pipeline → move to Processed.
    Returns: summary dict
    """
    folder_name = config["google_drive"]["folder_name"]
    processed_folder = config["google_drive"]["processed_folder"]

    print(f"\n[WATCH] Scanning: {folder_name}")
    print(f"[WATCH] Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # List new invoices in Drive folder
    new_files = monitor.list_new_invoices(folder_name)

    if not new_files:
        print("[WATCH] No new files found.")
        return {"scanned": True, "files_found": 0, "processed": 0, "errors": 0}

    print(f"[WATCH] Found {len(new_files)} new file(s)")

    # Download each file to temp dir, run pipeline
    processed = 0
    errors = 0
    temp_paths = []

    with tempfile.TemporaryDirectory() as tmpdir:
        for drive_file in new_files:
            file_id = drive_file["id"]
            file_name = drive_file["name"]
            local_path = os.path.join(tmpdir, file_name)

            print(f"  → Downloading: {file_name}")
            success = monitor.download_file(file_id, local_path)

            if not success:
                print(f"  [ERROR] Download failed: {file_name}")
                errors += 1
                continue

            temp_paths.append((file_id, local_path, file_name))

        if temp_paths:
            # Run pipeline on all downloaded files at once
            file_paths = [p[1] for p in temp_paths]
            result = client.run_pipeline(file_paths)

            if result.get("success"):
                processed = len(temp_paths)
                # Move to Processed folder
                for file_id, _, file_name in temp_paths:
                    print(f"  → Moving to Processed: {file_name}")
                    monitor.move_file_to_processed(file_id, processed_folder)
            else:
                errors = len(temp_paths)
                print(f"  [ERROR] Pipeline failed: {result}")

    summary = {
        "timestamp": datetime.now().isoformat(),
        "files_found": len(new_files),
        "processed": processed,
        "errors": errors,
    }

    # Log scan result
    log_entry = json.dumps(summary) + "\n"
    with open(LOGS_DIR / "watch.log", "a") as f:
        f.write(log_entry)

    return summary


def main():
    parser = argparse.ArgumentParser(description="Retail Audit — Drive Watcher")
    parser.add_argument("--interval", type=int, default=DEFAULT_INTERVAL,
                        help=f"Poll interval in seconds (default: {DEFAULT_INTERVAL})")
    parser.add_argument("--once", action="store_true",
                        help="Run single scan then exit (for cron use)")
    parser.add_argument("--config", default="config/retail-rules.yaml",
                        help="Config file path")
    args = parser.parse_args()

    print("[WATCH] Retail Audit Client — Drive Watcher")
    print(f"[WATCH] Interval: {args.interval}s | Single run: {args.once}")

    config = load_config(args.config)

    # Init Drive monitor
    monitor = GoogleDriveMonitor(config)
    if not monitor.service:
        print("[FATAL] Google Drive authentication failed. Check .env and service-account-key.json")
        sys.exit(1)

    # Init pipeline client (production mode)
    client = RetailAuditClient(config_path=args.config, demo_mode=False)

    if args.once:
        # Single scan — used by cron
        summary = scan_and_process(monitor, client, config)
        print(f"\n[WATCH] Done. Processed: {summary['processed']}, Errors: {summary['errors']}")
        return

    # Continuous loop
    print(f"[WATCH] Watching Drive. Ctrl+C to stop.\n")
    while True:
        try:
            summary = scan_and_process(monitor, client, config)
            print(f"[WATCH] Scan done — processed: {summary['processed']}, errors: {summary['errors']}")
            print(f"[WATCH] Next scan in {args.interval}s...")
            time.sleep(args.interval)
        except KeyboardInterrupt:
            print("\n[WATCH] Stopped.")
            break
        except Exception as e:
            print(f"[WATCH ERROR] {e}")
            print(f"[WATCH] Retrying in {args.interval}s...")
            time.sleep(args.interval)


if __name__ == "__main__":
    main()
