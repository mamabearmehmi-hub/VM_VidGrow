"""Transcription handler - Convert audio to text via Twilio/Otter"""

from datetime import datetime


class TranscriptionHandler:
    async def transcribe(self, call_data: dict) -> str:
        """
        Transcribe call audio to text.
        In production: integrate with Twilio transcription or Otter.ai
        For now: placeholder that expects recording_url to be populated post-call.
        """
        # Twilio transcription webhook will deliver transcript asynchronously
        # This is called after call ends with recording_url populated
        if not call_data.get("recording_url"):
            return "[Transcription pending: recording not available]"

        # In production: call transcription API
        # For demo: return placeholder
        return "[Sample transcript: caller requested facial appointment at 3pm tomorrow]"

    async def get_transcript(self, call_sid: str) -> str:
        """Fetch transcript from cache/DB by call_sid"""
        # Placeholder: in production, query DB or cache
        return "[Cached transcript for call {call_sid}]"


# Singleton instance
transcription_handler = TranscriptionHandler()
