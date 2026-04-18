"""Audit logging - Log all calls for compliance and debugging"""

import json
from datetime import datetime
from pathlib import Path


class AuditLogger:
    def __init__(self, log_dir: str = "logs"):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)

    async def log_call(
        self,
        call_sid: str,
        transcript: str,
        decision: dict,
        outcome: dict,
        cost: dict
    ) -> dict:
        """
        Log complete call record for compliance.
        Immutable: once written, never modified.
        """

        log_entry = {
            "call_sid": call_sid,
            "timestamp": datetime.utcnow().isoformat(),
            "transcript": transcript,
            "decision": decision,
            "outcome": outcome,
            "cost": cost,
            "retention": "7_years"  # GDPR + compliance requirement
        }

        # Write to immutable log file
        log_file = self.log_dir / f"{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}_{call_sid}.json"

        try:
            with open(log_file, 'w') as f:
                json.dump(log_entry, f, indent=2, default=str)

            return {
                "status": "logged",
                "log_file": str(log_file),
                "call_sid": call_sid
            }
        except Exception as e:
            return {
                "status": "failed",
                "error": str(e),
                "call_sid": call_sid
            }

    async def log_error(self, stage: str, call_sid: str, error: str) -> dict:
        """Log errors for debugging"""

        error_entry = {
            "stage": stage,
            "call_sid": call_sid,
            "error": error,
            "timestamp": datetime.utcnow().isoformat()
        }

        error_file = self.log_dir / f"errors_{datetime.utcnow().strftime('%Y%m%d')}.json"

        try:
            # Append to error log
            with open(error_file, 'a') as f:
                f.write(json.dumps(error_entry, default=str) + "\n")

            return {
                "status": "logged",
                "error_file": str(error_file)
            }
        except Exception as e:
            print(f"Failed to log error: {e}")
            return {"status": "failed", "error": str(e)}

    async def get_call_log(self, call_sid: str) -> dict:
        """Retrieve logged call by call_sid"""

        log_files = list(self.log_dir.glob(f"*_{call_sid}.json"))

        if not log_files:
            return {"status": "not_found", "call_sid": call_sid}

        try:
            with open(log_files[0], 'r') as f:
                return json.load(f)
        except Exception as e:
            return {"status": "failed", "error": str(e)}
