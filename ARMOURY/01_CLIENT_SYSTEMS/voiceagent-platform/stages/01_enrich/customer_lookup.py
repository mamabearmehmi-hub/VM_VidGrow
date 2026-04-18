class CustomerLookup:
    async def lookup(self, phone_number: str, crm_config: dict):
        return {"phone": phone_number, "is_new": True, "visit_count": 0}
customer_lookup = CustomerLookup()
