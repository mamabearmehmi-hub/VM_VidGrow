# Adding a New Use Case — Template Guide

Target: new use case live in < 2 hours. Zero code changes required.

---

## What You Need to Create

One YAML config file: `configs/{use_case}_config.yaml`

That's it. No Python changes. No agent.py edits.

---

## Template (copy and fill)

```yaml
workflow: inbound_booking        # or outbound_prospecting

use_case: YOUR_USE_CASE          # e.g. medspa, realestate, outbound
from_number: "+1XXXXXXXXXX"      # Twilio number for this use case
owner_phone: "+1XXXXXXXXXX"      # Escalation target

qualification_rules:
  - extract: [name, PRIMARY_INTEREST, time_preference]   # adjust to use case
  - check: calendar_availability
  - score: booking_readiness
  - action: book_if_ready OR follow_up_sms_if_uncertain

integrations:
  calendar:
    type: google_calendar
    service_account_path: "creds/google-service-account.json"
    calendar_id: "CALENDAR_ID@example.com"

  sms:
    type: twilio
    account_sid: ${TWILIO_ACCOUNT_SID}
    auth_token: ${TWILIO_AUTH_TOKEN}
    from_number: "+1XXXXXXXXXX"

  crm:
    type: none                   # or hubspot, acuity — extension point in customer_lookup.py

  webhook:
    - type: google_sheets
      sheet_id: "YOUR_SHEET_ID"
      worksheet: "Bookings"

escalation:
  - condition: customer_angry
    action: warm_transfer_to_owner
    owner_phone: "+1XXXXXXXXXX"

  - condition: system_error
    action: callback_request
    callback_delay_minutes: 30

follow_up:
  - trigger: booking_confirmed
    delay_hours: 24
    message: "Hi {name}! Reminder: your {treatment} is tomorrow at {time}. Reply STOP to unsubscribe."

  - trigger: no_booking
    delay_hours: 4
    message: "Hi {name}! We still have slots available. Reply to book or we'll call you back."

prompts:
  system: |
    YOU WRITE THE SYSTEM PROMPT HERE.
    Keep it under 150 words. Define role, tone, goal.
    See ref/prompt_library.md for examples.

  booking_ready: "YOUR BOOKING CONFIRMATION MESSAGE"
  booking_uncertain: "YOUR CALLBACK OFFER MESSAGE"
  escalation: "YOUR WARM TRANSFER MESSAGE"

scoring_rules:
  high_confidence:
    threshold: 0.8

  medium_confidence:
    threshold: 0.5

  low_confidence:
    threshold: 0.3

escalation_rules:
  - score >= 0.8: book_immediately
  - 0.5 <= score < 0.8: offer_callback
  - score < 0.5: escalate_to_human
  - customer_angry: escalate_immediately
  - after_hours: callback_only

services:
  - name: "SERVICE_NAME"
    duration_minutes: 60
    price: 100

compliance:
  gdpr_compliant: true
  data_retention_days: 90
  audit_logging: detailed
```

---

## Routing (how calls reach the right config)

Twilio routes calls to `/inbound`. The `To` number maps to use case:

```python
# agent.py line ~249
use_case = request.To.split('@')[0].lower()   # e.g. +1medspa → medspa
```

**Option A — phone number per use case:**
- Buy separate Twilio numbers per use case
- Each maps to its own config YAML
- No code change required

**Option B — subdomain routing:**
- Route via Twilio subaccount or SIP domain
- Extract use_case from `To` header

---

## Checklist Before Going Live

- [ ] Config YAML created and validated (no empty required fields)
- [ ] Twilio number purchased and pointing to `/inbound`
- [ ] Google Calendar service account has write access to target calendar
- [ ] SMS `from_number` verified in Twilio console
- [ ] `owner_phone` tested (warm transfer rings correctly)
- [ ] Demo call run against sample transcript from `demo/`
- [ ] Audit log confirmed writing to `logs/` (check after first call)

---

## Live Use Cases

| Use Case | Config | Status |
|----------|--------|--------|
| medspa | configs/medspa_config.yaml | ✅ Production |
| realestate | configs/realestate_config.yaml | 🔧 Ready (needs Twilio number) |
| outbound | configs/outbound_config.yaml | 🔧 Ready (needs Twilio number) |
