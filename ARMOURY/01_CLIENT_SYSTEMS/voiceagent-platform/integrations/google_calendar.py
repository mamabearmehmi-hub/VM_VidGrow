"""Google Calendar integration — thin wrapper over CalendarSync."""
import importlib


def _get_calendar_sync():
    mod = importlib.import_module("stages.03_report.calendar_sync")
    return mod.CalendarSync


class GoogleCalendarSync:
    """Facade used by agent.py; delegates to CalendarSync in stage 03."""

    def __init__(self, service_account_path: str = None, calendar_id: str = None):
        cls = _get_calendar_sync()
        self._sync = cls(service_account_path=service_account_path, calendar_id=calendar_id)

    async def check_availability(self, date: str, hours: list = None) -> list:
        return await self._sync.check_availability(date, hours)

    async def book(self, customer: dict, time_slot: str, config: dict) -> dict:
        return await self._sync.book(customer, time_slot, config)
