"""Claude conversation handler — qualification via multi-turn Claude conversation."""

import json
import os
from datetime import datetime, timezone

import anthropic


# ---------------------------------------------------------------------------
# AnthropicAPIClient
# Responsibility: owns SDK client, executes API calls, counts tokens.
# Code Health target: Modularity 10, Complexity 9, Cohesion 10, Coupling 10
# ---------------------------------------------------------------------------

class AnthropicAPIClient:
    """Thin wrapper over the Anthropic SDK. One responsibility: call the API."""

    def __init__(self, api_key: str = None):
        self._client = anthropic.Anthropic(api_key=api_key or os.getenv("ANTHROPIC_API_KEY"))

    def complete(self, system: str, messages: list, max_tokens: int = 300) -> anthropic.types.Message:
        return self._client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=max_tokens,
            system=system,
            messages=messages,
        )


# ---------------------------------------------------------------------------
# IntentExtractor
# Responsibility: extract structured booking intent from a Claude response.
# Uses Claude (structured JSON) — not keyword matching.
# ---------------------------------------------------------------------------

_INTENT_SCHEMA = {
    "service": "string or null — treatment requested (e.g. 'Facial', 'Massage')",
    "time_preference": "string or null — e.g. '3pm', 'tomorrow morning'",
    "confirmed": "boolean — caller agreed to a specific slot",
    "needs_callback": "boolean — caller asked for a call back",
    "escalate": "boolean — caller wants a human or expressed frustration",
}

_INTENT_SYSTEM = (
    "You are a data-extraction assistant. Read the receptionist's response and return "
    "ONLY valid JSON matching this schema — no markdown, no commentary:\n"
    + json.dumps(_INTENT_SCHEMA, indent=2)
)


class IntentExtractor:
    """Extracts structured intent JSON from a conversation response via Claude."""

    def __init__(self, api_client: AnthropicAPIClient):
        self._client = api_client

    def extract(self, conversation_response: str) -> dict:
        msg = self._client.complete(
            system=_INTENT_SYSTEM,
            messages=[{"role": "user", "content": conversation_response}],
            max_tokens=150,
        )
        raw = msg.content[0].text.strip()
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return {
                "service": None,
                "time_preference": None,
                "confirmed": False,
                "needs_callback": False,
                "escalate": False,
            }


# ---------------------------------------------------------------------------
# ConversationOrchestrator
# Responsibility: build context-aware prompt, run conversation turn, return result.
# Delegates API calls to AnthropicAPIClient and intent parsing to IntentExtractor.
# ---------------------------------------------------------------------------

class ConversationOrchestrator:
    """Runs one qualification turn with Claude given transcript + context."""

    def __init__(self, api_client: AnthropicAPIClient, intent_extractor: IntentExtractor):
        self._client = api_client
        self._intent = intent_extractor

    def _build_system_prompt(self, use_case: str, config_system: str) -> str:
        if config_system:
            return config_system
        return (
            f"You are a friendly {use_case} receptionist. "
            "Your job: understand what the caller wants, check availability, "
            "qualify them, and guide them to a booking or escalate to human. "
            "Be concise and warm. Ask ONE question at a time."
        )

    def _build_user_message(self, transcript: str, customer: dict, availability: dict) -> str:
        slots_today = availability.get("slots_today", ["3:00 PM", "4:30 PM"])
        slots_tomorrow = availability.get("slots_tomorrow", ["10:00 AM", "2:00 PM"])
        return (
            f'Caller transcript: "{transcript}"\n\n'
            f"Customer: new={customer.get('is_new', True)}, "
            f"visits={customer.get('visit_count', 0)}, "
            f"preferences={customer.get('preferences', [])}\n\n"
            f"Available today: {slots_today}\n"
            f"Available tomorrow: {slots_tomorrow}\n\n"
            "Acknowledge their request, offer 2-3 slots, ask which works best. "
            "If they confirm, say you've booked them. If uncertain, ask ONE clarifying question."
        )

    def run(self, transcript: str, context: dict, prompts: dict) -> dict:
        use_case = context.get("use_case", "medspa")
        customer = context.get("customer", {})
        availability = context.get("availability", {})

        system = self._build_system_prompt(use_case, prompts.get("system", ""))
        user_msg = self._build_user_message(transcript, customer, availability)
        messages = [{"role": "user", "content": user_msg}]

        response_msg = self._client.complete(system=system, messages=messages)
        response_text = response_msg.content[0].text
        intent = self._intent.extract(response_text)

        return {
            "transcript": transcript,
            "claude_response": response_text,
            "messages": messages + [{"role": "assistant", "content": response_text}],
            "intent": intent,
            "tokens_used": response_msg.usage.input_tokens + response_msg.usage.output_tokens,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "status": "ok",
        }


# ---------------------------------------------------------------------------
# Module-level singleton — wired at import time from env
# ---------------------------------------------------------------------------

def _build_singleton() -> ConversationOrchestrator:
    client = AnthropicAPIClient()
    extractor = IntentExtractor(client)
    return ConversationOrchestrator(client, extractor)


_orchestrator = _build_singleton()


async def run(transcript: str, context: dict, prompts: dict) -> dict:
    """Async wrapper — ConversationOrchestrator.run is sync (SDK is sync)."""
    return _orchestrator.run(transcript, context, prompts)


# Expose as module-level callable matching agent.py usage:
# `await claude_conversation.run(transcript, context, prompts)`
claude_conversation = type("claude_conversation", (), {"run": staticmethod(run)})()
