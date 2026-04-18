"""Customer lookup — resolves caller phone to CRM record (demo mode: returns default)."""


class CustomerLookup:
    """Looks up customer record by phone number.

    Production: query CRM (HubSpot, Acuity, etc.) via config.
    Demo mode: returns new-customer defaults — no external calls needed.
    """

    async def lookup(self, phone_number: str, crm_config: dict) -> dict:
        crm_type = crm_config.get("type", "none")

        if crm_type == "none" or not crm_config:
            return self._default_customer(phone_number)

        # Extension point: add CRM-specific lookup here
        return self._default_customer(phone_number)

    def _default_customer(self, phone_number: str) -> dict:
        return {
            "phone": phone_number,
            "name": None,
            "is_new": True,
            "visit_count": 0,
            "preferences": [],
            "source": "demo",
        }


customer_lookup = CustomerLookup()
