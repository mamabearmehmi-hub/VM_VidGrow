class AvailabilityChecker:
    async def check(self, context: dict, integration_config: dict):
        return {"slots_today": ["3:00 PM", "4:30 PM"], "slots_tomorrow": ["10:00 AM", "2:00 PM"], "best_slot": "3:00 PM"}
availability_checker = AvailabilityChecker()
