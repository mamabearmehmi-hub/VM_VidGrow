"""Decision engine - Determine action (book, escalate, callback)"""

from datetime import datetime


class DecisionEngine:
    async def decide(
        self,
        score: dict,
        availability: dict,
        escalation_rules: dict
    ) -> dict:
        """
        Make booking decision based on:
        1. Confidence score (0-1)
        2. Escalation rules from config
        3. Availability

        Returns action: book, escalate, callback
        """

        confidence = score.get("confidence", 0.0)
        intent = score.get("intent", {})

        # Default decision
        decision = {
            "action": "callback",  # default fallback
            "reason": "uncertain",
            "time_slot": None,
            "owner_escalate": False,
            "timestamp": datetime.utcnow()
        }

        # Check escalation rules first
        if intent.get("escalate"):
            decision["action"] = "escalate"
            decision["reason"] = "customer_requested_human"
            decision["owner_escalate"] = True
            return decision

        if intent.get("needs_callback"):
            decision["action"] = "callback"
            decision["reason"] = "customer_needs_callback"
            return decision

        # Use confidence score to decide
        if confidence >= 0.8 and intent.get("confirmed"):
            # High confidence + confirmed = BOOK immediately
            decision["action"] = "book"
            decision["reason"] = "high_confidence_confirmed"
            decision["time_slot"] = availability.get("best_slot")
            return decision

        elif confidence >= 0.5:
            # Medium confidence = CALLBACK to confirm
            decision["action"] = "callback"
            decision["reason"] = "medium_confidence_callback"
            return decision

        else:
            # Low confidence = ESCALATE to human
            decision["action"] = "escalate"
            decision["reason"] = "low_confidence_escalate"
            decision["owner_escalate"] = True
            return decision


# Singleton instance
decision_engine = DecisionEngine()
