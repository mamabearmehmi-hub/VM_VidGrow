"""
Stages package.
Numeric-prefixed subdirs (00_ingest etc.) can't be referenced as Python
identifiers. importlib loads them by string name and this module re-exports
the singletons so agent.py can do `from stages import call_receiver`.
"""
import importlib


def _load(module_path: str, attr: str):
    mod = importlib.import_module(module_path)
    return getattr(mod, attr)


call_receiver          = _load("stages.00_ingest.call_receiver",      "call_receiver")
transcription_handler  = _load("stages.00_ingest.transcription_handler", "transcription_handler")
customer_lookup        = _load("stages.01_enrich.customer_lookup",    "customer_lookup")
context_builder        = _load("stages.01_enrich.context_builder",    "context_builder")
availability_checker   = _load("stages.01_enrich.availability_checker", "availability_checker")
claude_conversation    = _load("stages.02_score.claude_conversation",  "claude_conversation")
qualification_score    = _load("stages.02_score.qualification_score",  "qualification_score")
decision_engine        = _load("stages.02_score.decision_engine",      "decision_engine")
calendar_sync          = _load("stages.03_report.calendar_sync",       "calendar_sync")
sms_dispatcher         = _load("stages.03_report.sms_dispatcher",      "sms_dispatcher")
crm_update             = _load("stages.03_report.crm_update",          "crm_update")
webhook_dispatcher     = _load("stages.03_report.webhook_dispatcher",  "webhook_dispatcher")

__all__ = [
    "call_receiver", "transcription_handler",
    "customer_lookup", "context_builder", "availability_checker",
    "claude_conversation", "qualification_score", "decision_engine",
    "calendar_sync", "sms_dispatcher", "crm_update", "webhook_dispatcher",
]
