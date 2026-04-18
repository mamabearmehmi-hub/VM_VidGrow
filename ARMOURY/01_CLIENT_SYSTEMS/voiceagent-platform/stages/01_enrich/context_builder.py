"""Context builder — assembles enriched context dict passed to scoring stage."""


class ContextBuilder:
    """Builds a unified context object from transcript, customer, and config.

    Adds use_case, service list, and prompt references so stage 02 has everything
    needed without querying config again.
    """

    async def build(self, transcript: str, customer: dict, config: dict) -> dict:
        return {
            "transcript": transcript,
            "customer": customer,
            "use_case": config.get("use_case", "medspa"),
            "services": [s["name"] for s in config.get("services", [])],
            "prompts": config.get("prompts", {}),
            "escalation_rules": config.get("escalation_rules", {}),
        }


context_builder = ContextBuilder()
