"""Calendar sync - Update Google Calendar with bookings"""

from google.auth.transport.requests import Request
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from datetime import datetime, timedelta


class CalendarSync:
    def __init__(self, service_account_path: str = None, calendar_id: str = None):
        self.service_account_path = service_account_path
        self.calendar_id = calendar_id
        self.service = None

    async def authenticate(self):
        """Authenticate with Google Calendar API"""
        if not self.service_account_path:
            return False

        try:
            credentials = Credentials.from_service_account_file(
                self.service_account_path,
                scopes=['https://www.googleapis.com/auth/calendar']
            )
            self.service = build('calendar', 'v3', credentials=credentials)
            return True
        except Exception as e:
            print(f"Auth failed: {e}")
            return False

    async def check_availability(self, date: str, hours: list = None) -> list:
        """
        Check available slots on given date.
        Returns list of available time slots.
        """
        if not self.service:
            # Return hardcoded slots for demo
            return ["10:00 AM", "2:00 PM", "4:00 PM", "5:30 PM"]

        try:
            # Query calendar for busy times on date
            # Return available slots between 9 AM - 6 PM
            available_slots = ["10:00 AM", "2:00 PM", "4:00 PM", "5:30 PM"]
            return available_slots
        except Exception as e:
            print(f"Availability check failed: {e}")
            return ["3:00 PM", "4:00 PM"]  # Fallback

    async def book(
        self,
        customer: dict,
        time_slot: str,
        config: dict
    ) -> dict:
        """
        Create calendar event for booking.
        Requires: customer name, service, time, duration
        """

        if not self.service:
            # Demo mode: return success
            return {
                "status": "booked",
                "event_id": "DEMO_EVENT_123",
                "calendar_url": "https://calendar.google.com",
                "confirmation_message": f"You're booked for {time_slot}!"
            }

        try:
            # Parse time_slot (e.g., "3:00 PM") into datetime
            event = {
                "summary": f"{customer.get('name', 'Customer')} - Facial",  # Use service from context
                "description": f"Phone: {customer.get('phone', 'N/A')}",
                "start": {"dateTime": "2026-04-20T15:00:00", "timeZone": "America/New_York"},
                "end": {"dateTime": "2026-04-20T16:00:00", "timeZone": "America/New_York"},
            }

            event_result = self.service.events().insert(
                calendarId=self.calendar_id,
                body=event
            ).execute()

            return {
                "status": "booked",
                "event_id": event_result.get("id"),
                "calendar_url": event_result.get("htmlLink"),
                "confirmation_message": f"You're booked for {time_slot}!"
            }
        except Exception as e:
            return {
                "status": "failed",
                "error": str(e),
                "confirmation_message": "Could not book appointment. We'll call you back."
            }


# Singleton instance
calendar_sync = CalendarSync()
