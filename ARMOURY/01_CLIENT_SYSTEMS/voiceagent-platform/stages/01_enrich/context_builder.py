class ContextBuilder:
    async def build(self, transcript: str, customer: dict, config: dict):
        return {"transcript": transcript, "customer": customer, "use_case": "medspa"}
context_builder = ContextBuilder()
