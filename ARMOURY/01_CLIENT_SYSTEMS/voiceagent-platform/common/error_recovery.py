class ErrorRecovery:
    async def fallback_ingest(self, call_sid: str, from_number: str):
        return {"call_sid": call_sid, "status": "fallback_ingest", "from": from_number}
error_handler = ErrorRecovery()
