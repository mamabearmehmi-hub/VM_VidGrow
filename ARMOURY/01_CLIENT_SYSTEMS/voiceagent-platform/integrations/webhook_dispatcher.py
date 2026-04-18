"""Webhook integration — thin wrapper over WebhookDispatcher in stage 03."""
import importlib


def _get_dispatcher_cls():
    mod = importlib.import_module("stages.03_report.webhook_dispatcher")
    return mod.WebhookDispatcher


class WebhookDispatcher:
    """Facade used by agent.py; delegates to stage 03 WebhookDispatcher."""

    def __init__(self):
        cls = _get_dispatcher_cls()
        self._dispatcher = cls()

    async def dispatch(self, call_data: dict, outcome: dict, config: dict) -> dict:
        return await self._dispatcher.dispatch(call_data, outcome, config)
