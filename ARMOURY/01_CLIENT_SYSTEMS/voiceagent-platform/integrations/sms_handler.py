"""SMS integration — thin wrapper over SMSDispatcher."""
import importlib
import os


def _get_sms_dispatcher_cls():
    mod = importlib.import_module("stages.03_report.sms_dispatcher")
    return mod.SMSDispatcher


class SMSHandler:
    """Facade used by agent.py; delegates to SMSDispatcher in stage 03."""

    def __init__(self):
        cls = _get_sms_dispatcher_cls()
        self._dispatcher = cls(
            account_sid=os.getenv("TWILIO_ACCOUNT_SID"),
            auth_token=os.getenv("TWILIO_AUTH_TOKEN"),
            from_number=os.getenv("TWILIO_FROM_NUMBER"),
        )

    async def send(self, to_number: str, decision: dict, config: dict) -> dict:
        return await self._dispatcher.send(to_number, decision, config)
