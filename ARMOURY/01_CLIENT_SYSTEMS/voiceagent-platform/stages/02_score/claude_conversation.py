"""Claude conversation handler - Multi-turn AI for qualification"""

from anthropic import Anthropic
from datetime import datetime


class ClaudeConversation:
    def __init__(self, api_key: str = None):
        self.client = Anthropic(api_key=api_key)

    async def run(
        self,
        initial_transcript: str,
        context: dict,
        prompts: dict,
        system_prompt: str = None
    ) -> dict:
        """
        Run multi-turn conversation with Claude to:
        1. Extract caller intent (treatment type, preferred time)
        2. Ask clarifying questions if needed
        3. Assess readiness to book
        4. Generate response for Twilio TTS
        """

        use_case = context.get("use_case", "medspa")
        customer = context.get("customer", {})
        availability = context.get("availability", {})

        # Build system prompt if not provided
        if not system_prompt:
            system_prompt = prompts.get("system", f"""
You are a friendly {use_case} receptionist. Your job is to:
1. Understand what the caller wants
2. Check if you can help (availability, services, etc.)
3. Qualify them (are they ready to book now, or do they need to reschedule?)
4. Guide them to a booking or escalate to human

Be concise, warm, and professional. Ask ONE question at a time.
            """)

        messages = [
            {
                "role": "user",
                "content": f"""
Caller transcript: "{initial_transcript}"

Customer context:
- Is new customer: {customer.get('is_new', True)}
- Previous visits: {customer.get('visit_count', 0)}
- Preferred services: {customer.get('preferences', [])}

Available slots today:
{availability.get('slots_today', ['3:00 PM', '4:30 PM', '5:00 PM'])}

Available slots tomorrow:
{availability.get('slots_tomorrow', ['10:00 AM', '2:00 PM'])}

Your response should:
1. Acknowledge their request
2. Extract: treatment type, preferred time, any special requests
3. Offer 2-3 available slots
4. Ask: "Which time works best for you?"
5. If they agree, say: "Perfect! I've booked you for [time]."
6. If they hesitate or ask questions, ask ONE clarifying question.

Keep it conversational, not robotic. Be confident but flexible.
            """
            }
        ]

        # Call Claude with streaming for real-time response
        response_text = ""
        async with self.client.messages.stream(
            model="claude-3-5-sonnet-20241022",
            max_tokens=300,
            system=system_prompt,
            messages=messages
        ) as stream:
            async for text in stream.text_stream:
                response_text += text

        return {
            "transcript": initial_transcript,
            "claude_response": response_text,
            "messages": messages + [{"role": "assistant", "content": response_text}],
            "timestamp": datetime.utcnow(),
            "tokens_used": len(response_text.split()),  # Rough estimate
            "status": "ok"
        }

    async def extract_intent(self, response: str, config: dict) -> dict:
        """Extract structured intent from Claude response"""
        # In production: use Claude to extract JSON
        # For now: simple keyword matching
        intent = {
            "service": None,
            "time_preference": None,
            "confirmed": False,
            "needs_callback": False,
            "escalate": False
        }

        response_lower = response.lower()

        # Simple matching (replace with Claude JSON extraction in Phase 3)
        if "perfect" in response_lower or "confirmed" in response_lower or "booked" in response_lower:
            intent["confirmed"] = True
        if "callback" in response_lower or "call back" in response_lower:
            intent["needs_callback"] = True
        if "manager" in response_lower or "owner" in response_lower or "speak to" in response_lower:
            intent["escalate"] = True

        return intent


# Singleton instance
claude_conversation = ClaudeConversation()
