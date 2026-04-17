#!/usr/bin/env python3
"""
Retail Audit Client — Orchestrator
Processes invoices: Ingest → Enrich → Score → Report
Extensible for any retail use case (sandwich shop, restaurant, retail chain)
"""

import json
import sys
import os
from pathlib import Path
from datetime import datetime
import argparse
from typing import Dict, List, Any
import hashlib
import yaml

# Import stages
from stages.stage_00_ingest import IngestStage
from stages.stage_01_enrich import EnrichStage
from stages.stage_02_score import ScoreStage
from stages.stage_03_report import ReportStage

class RetailAuditClient:
    def __init__(self, config_path: str = "config/retail-rules.yaml", demo_mode: bool = False):
        """Initialize audit client with config."""
        self.config_path = config_path
        self.demo_mode = demo_mode
        self.runs_dir = Path("runs")
        self.runs_dir.mkdir(exist_ok=True)

        # Load config
        with open(config_path) as f:
            self.config = yaml.safe_load(f)

        # Load reference data
        with open("ref/master_items.json") as f:
            self.master_items = json.load(f)

        with open("ref/vendor_catalog.json") as f:
            self.vendor_catalog = json.load(f)

        # Initialize stages
        self.ingest = IngestStage(self.config)
        self.enrich = EnrichStage(self.config, self.master_items, self.vendor_catalog)
        self.score = ScoreStage(self.config)
        self.report = ReportStage(self.config)

        print(f"[RETAIL AUDIT CLIENT] Initialized. Demo mode: {self.demo_mode}")

    def run_pipeline(self, input_files: List[str]) -> Dict[str, Any]:
        """Run full 4-stage pipeline on input files."""
        run_id = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Stage 0: Ingest
        print(f"\n[STAGE 0] Ingesting {len(input_files)} files...")
        ingest_result = self.ingest.process(input_files)
        self._log_stage("00_ingest", run_id, ingest_result)

        if not ingest_result["success"]:
            print(f"[ERROR] Ingest failed: {ingest_result['errors']}")
            return ingest_result

        # Stage 1: Enrich
        print(f"[STAGE 1] Enriching {len(ingest_result['documents'])} documents...")
        enrich_result = self.enrich.process(ingest_result["documents"])
        self._log_stage("01_enrich", run_id, enrich_result)

        if not enrich_result["success"]:
            print(f"[ERROR] Enrich failed: {enrich_result['errors']}")
            return enrich_result

        # Stage 2: Score
        print(f"[STAGE 2] Scoring {len(enrich_result['documents'])} documents...")
        score_result = self.score.process(enrich_result["documents"])
        self._log_stage("02_score", run_id, score_result)

        if not score_result["success"]:
            print(f"[ERROR] Score failed: {score_result['errors']}")
            return score_result

        # Stage 3: Report
        print(f"[STAGE 3] Reporting {len(score_result['documents'])} documents...")
        report_result = self.report.process(score_result["documents"], self.config, demo_mode=self.demo_mode)
        self._log_stage("03_report", run_id, report_result)

        print(f"\n[SUCCESS] Pipeline complete. Run ID: {run_id}")
        return {
            "success": True,
            "run_id": run_id,
            "ingest": ingest_result,
            "enrich": enrich_result,
            "score": score_result,
            "report": report_result
        }

    def _log_stage(self, stage_name: str, run_id: str, result: Dict[str, Any]):
        """Log stage results to runs/ folder (immutable audit trail)."""
        log_file = self.runs_dir / f"{stage_name}_{run_id}.json"
        with open(log_file, "w") as f:
            json.dump({
                "timestamp": datetime.now().isoformat(),
                "stage": stage_name,
                "run_id": run_id,
                "result": result
            }, f, indent=2, default=str)
        print(f"  → Logged to {log_file}")

def main():
    parser = argparse.ArgumentParser(description="Retail Audit Client")
    parser.add_argument("--demo", action="store_true", help="Run demo mode (offline, no API calls)")
    parser.add_argument("--config", default="config/retail-rules.yaml", help="Config file path")
    parser.add_argument("--files", nargs="+", required=True, help="Input invoice files")

    args = parser.parse_args()

    client = RetailAuditClient(config_path=args.config, demo_mode=args.demo)
    result = client.run_pipeline(args.files)

    # Print summary
    if result["success"]:
        print(f"\n{'='*60}")
        print(f"INVOICE AUDIT SUMMARY")
        print(f"{'='*60}")
        report = result["report"]
        if "summary" in report:
            print(json.dumps(report["summary"], indent=2))
    else:
        print(f"\n[FATAL] Pipeline failed: {result}")
        sys.exit(1)

if __name__ == "__main__":
    main()
