"""SMS dispatcher - Send confirmations and follow-ups"""

from twilio.rest import Client
from datetime import datetime


class SMSDispatcher:
    def __init__(self, account_sid: str = None, auth_token: str = None, from_number: str = None):
        self.client = Client(account_sid, auth_token) if account_sid else None
        self.from_number = from_number

    async def send(
        self,
        to_number: str,
        decision: dict,
        config: dict
    ) -> dict:
        """
        Send SMS based on decision action.
        - If booked: confirmation with time
        - If callback: follow-up offer
        - If escalated: human will handle
        """

        action = decision.get("action", "callback")
        time_slot = decision.get("time_slot")

        if action == "book":
            message = f"""Hi! Your appointment is confirmed for {time_slot}.
We'll text you tomorrow as a reminder. Reply STOP to unsubscribe."""

        elif action == "callback":
            message = """Thanks for calling! We'll have someone call you back within the next 30 minutes to confirm your appointment."""

        elif action == "escalate":
            message = """Our team will be with you shortly. Thanks for your patience!"""

        else:
            message = """Thanks for calling! We look forward to seeing you soon."""

        # Send via Twilio (in production)
        if self.client:
            try:
                result = self.client.messages.create(
                    body=message,
                    from_=self.from_number,
                    to=to_number
                )
                return {
                    "status": "sent",
                    "to": to_number,
                    "message_sid": result.sid,
                    "timestamp": datetime.utcnow()
                }
            except Exception as e:
                return {
                    "status": "failed",
                    "error": str(e),
                    "to": to_number,
                    "timestamp": datetime.utcnow()
                }

        # For testing/demo: just return success
        return {
            "status": "sent",
            "to": to_number,
            "message": message,
            "timestamp": datetime.utcnow()
        }


# Singleton instance
sms_dispatcher = SMSDispatcher()
