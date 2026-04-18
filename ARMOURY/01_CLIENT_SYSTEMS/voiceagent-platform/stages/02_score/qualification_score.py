"""Qualification scorer — derives confidence score from intent + availability + config rules."""


class QualificationScore:
    """Maps conversation intent signals to a 0.0–1.0 confidence score.

    Score thresholds (from medspa_config.yaml scoring_rules):
      high_confidence  >= 0.8  → book immediately
      medium_confidence >= 0.5 → offer callback
      low_confidence   < 0.5  → escalate to human
    """

    async def calculate(self, conversation: dict, availability: dict, rules: dict) -> dict:
        intent = conversation.get("intent", {})
        score = self._score_intent(intent, availability, rules)
        return {
            "confidence": score,
            "intent": intent,
            "reasoning": self._explain(score, intent),
        }

    def _score_intent(self, intent: dict, availability: dict, rules: dict) -> float:
        if intent.get("escalate"):
            return 0.0

        if intent.get("needs_callback"):
            return 0.4

        score = 0.5  # baseline for engaged caller

        if intent.get("confirmed"):
            score += 0.3

        if intent.get("service"):
            score += 0.1

        if intent.get("time_preference") and availability.get("best_slot"):
            score += 0.1

        return min(round(score, 2), 1.0)

    def _explain(self, score: float, intent: dict) -> str:
        if score >= 0.8:
            return "high_confidence: caller confirmed slot and service"
        if score >= 0.5:
            return "medium_confidence: caller engaged but not confirmed"
        return "low_confidence: escalation or unclear intent"


qualification_score = QualificationScore()
