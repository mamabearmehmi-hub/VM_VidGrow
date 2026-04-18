"""Webhook dispatcher - Push results to Google Sheets, Zapier, webhooks"""

import aiohttp
from datetime import datetime


class WebhookDispatcher:
    async def dispatch(
        self,
        call_data: dict,
        outcome: dict,
        config: dict
    ) -> dict:
        """
        Fire webhooks to external systems:
        - Google Sheets (add row to Bookings sheet)
        - Zapier (if configured)
        - Custom webhooks
        """

        dispatch_results = {}

        # Extract webhook configs
        webhooks = config.get("integrations", {}).get("webhook", [])

        for webhook_config in webhooks:
            webhook_type = webhook_config.get("type")

            if webhook_type == "google_sheets":
                dispatch_results["sheets"] = await self._dispatch_to_sheets(
                    call_data,
                    outcome,
                    webhook_config
                )

            elif webhook_type == "zapier":
                dispatch_results["zapier"] = await self._dispatch_to_zapier(
                    call_data,
                    outcome,
                    webhook_config
                )

            elif webhook_type == "custom":
                dispatch_results["custom"] = await self._dispatch_custom(
                    call_data,
                    outcome,
                    webhook_config
                )

        return dispatch_results

    async def _dispatch_to_sheets(self, call_data: dict, outcome: dict, config: dict) -> dict:
        """
        Append row to Google Sheets.
        Requires: sheet_id, worksheet name
        """
        sheet_id = config.get("sheet_id")
        worksheet = config.get("worksheet", "Bookings")

        # In production: use Google Sheets API to append
        # For demo: just return success
        row_data = [
            call_data.get("from"),
            call_data.get("customer", {}).get("name", "N/A"),
            call_data.get("decision", {}).get("action", "unknown"),
            call_data.get("decision", {}).get("time_slot", "N/A"),
            datetime.utcnow().isoformat()
        ]

        return {
            "status": "dispatched",
            "type": "google_sheets",
            "sheet_id": sheet_id,
            "worksheet": worksheet,
            "row": row_data,
            "timestamp": datetime.utcnow()
        }

    async def _dispatch_to_zapier(self, call_data: dict, outcome: dict, config: dict) -> dict:
        """Post to Zapier webhook"""
        webhook_url = config.get("webhook_url")

        payload = {
            "customer_phone": call_data.get("from"),
            "customer_name": call_data.get("customer", {}).get("name"),
            "action": call_data.get("decision", {}).get("action"),
            "time_slot": call_data.get("decision", {}).get("time_slot"),
            "outcome": outcome,
            "timestamp": datetime.utcnow().isoformat()
        }

        # In production: send via aiohttp
        # For demo: return success
        return {
            "status": "dispatched",
            "type": "zapier",
            "webhook_url": webhook_url,
            "payload": payload
        }

    async def _dispatch_custom(self, call_data: dict, outcome: dict, config: dict) -> dict:
        """Post to custom webhook"""
        webhook_url = config.get("webhook_url")

        payload = {
            "call_sid": call_data.get("call_sid"),
            "from": call_data.get("from"),
            "decision": call_data.get("decision"),
            "outcome": outcome
        }

        # In production: send via aiohttp POST
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(webhook_url, json=payload) as resp:
                    return {
                        "status": "sent",
                        "type": "custom",
                        "webhook_url": webhook_url,
                        "response_code": resp.status
                    }
        except Exception as e:
            return {
                "status": "failed",
                "type": "custom",
                "error": str(e)
            }


# Singleton instance
webhook_dispatcher = WebhookDispatcher()
