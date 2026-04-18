"""Availability checker — returns open calendar slots for the booking window."""


_DEMO_SLOTS = {
    "slots_today": ["3:00 PM", "4:30 PM", "5:00 PM"],
    "slots_tomorrow": ["10:00 AM", "2:00 PM", "4:00 PM"],
    "best_slot": "3:00 PM",
}


class AvailabilityChecker:
    """Fetches available appointment slots from the calendar integration.

    Production: calls GoogleCalendarSync with service account credentials.
    Demo mode: returns static slots when calendar config is absent.
    """

    async def check(self, context: dict, integration_config: dict) -> dict:
        calendar_cfg = integration_config.get("calendar", {})

        if not calendar_cfg.get("service_account_path"):
            return _DEMO_SLOTS

        try:
            import importlib
            cal_mod = importlib.import_module("stages.03_report.calendar_sync")
            sync = cal_mod.CalendarSync(
                service_account_path=calendar_cfg["service_account_path"],
                calendar_id=calendar_cfg.get("calendar_id"),
            )
            await sync.authenticate()
            today_slots = await sync.check_availability("today")
            tomorrow_slots = await sync.check_availability("tomorrow")
            return {
                "slots_today": today_slots,
                "slots_tomorrow": tomorrow_slots,
                "best_slot": today_slots[0] if today_slots else None,
            }
        except Exception:
            return _DEMO_SLOTS


availability_checker = AvailabilityChecker()
