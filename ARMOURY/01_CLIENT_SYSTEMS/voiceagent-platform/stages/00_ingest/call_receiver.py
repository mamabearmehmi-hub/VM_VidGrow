"""Inbound call receiver - Twilio webhook handler"""

from twilio.rest import Client
from datetime import datetime


class CallReceiver:
    def __init__(self, account_sid: str, auth_token: str):
        self.client = Client(account_sid, auth_token)

    async def handle_inbound(self, call_sid: str, from_number: str, config: dict) -> dict:
        """
        Capture inbound call metadata from Twilio webhook.
        In production: stream audio to transcription service.
        """
        return {
            "call_sid": call_sid,
            "from_number": from_number,
            "timestamp": datetime.utcnow(),
            "recording_url": None,  # Will be populated by Twilio after call ends
            "status": "received"
        }

    async def transfer_call(self, call_sid: str, target_number: str) -> dict:
        """Warm transfer to human (owner/receptionist)"""
        try:
            call = self.client.calls(call_sid).update(
                url=f"https://example.com/transfer?target={target_number}"
            )
            return {"status": "transfer_ok", "call_sid": call_sid, "target": target_number}
        except Exception as e:
            return {"status": "transfer_failed", "error": str(e)}

    async def request_callback(self, phone_number: str, context: str, delay_minutes: int = 30) -> dict:
        """Queue callback request for later"""
        return {
            "status": "callback_queued",
            "phone_number": phone_number,
            "callback_at": datetime.utcnow(),
            "context": context,
            "delay_minutes": delay_minutes
        }


# Singleton instance
call_receiver = CallReceiver(
    account_sid=None,  # Configured via env at runtime
    auth_token=None
)
