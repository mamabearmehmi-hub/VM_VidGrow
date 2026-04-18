"""Error recovery — fallback handlers for each pipeline stage."""

from datetime import datetime, timezone


class ErrorRecovery:
    """Provides safe fallback responses when a stage fails.

    Fallbacks are minimal but valid so the pipeline can complete and
    audit_logging can still record the failure.
    """

    async def fallback_ingest(self, call_sid: str, from_number: str) -> dict:
        return {
            "call_sid": call_sid,
            "from": from_number,
            "transcript": "[transcription unavailable]",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "status": "ingest_fallback",
        }

    async def fallback_enrich(self, ingest_result: dict) -> dict:
        return {
            **ingest_result,
            "customer": {"phone": ingest_result.get("from"), "is_new": True},
            "context": {"use_case": "medspa", "customer": {}, "prompts": {}},
            "availability": {"slots_today": [], "slots_tomorrow": [], "best_slot": None},
            "status": "enrich_fallback",
        }

    async def fallback_score(self, enrich_result: dict) -> dict:
        return {
            **enrich_result,
            "conversation": {"claude_response": "[unavailable]", "intent": {"escalate": True}},
            "score": {"confidence": 0.0, "intent": {"escalate": True}},
            "decision": {"action": "escalate", "reason": "score_stage_failed", "owner_escalate": True},
            "status": "score_fallback",
        }
