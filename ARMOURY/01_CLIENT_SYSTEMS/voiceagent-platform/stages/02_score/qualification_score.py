class QualificationScore:
    async def calculate(self, conversation: dict, availability: dict, rules: dict):
        return {"confidence": 0.75, "intent": {"confirmed": True, "escalate": False, "needs_callback": False}}
qualification_score = QualificationScore()
