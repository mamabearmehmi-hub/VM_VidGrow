# Voice Agent Platform — Phase 2

**AI-powered voice receptionist** for med spas, real estate, outbound prospecting. Handles inbound calls, qualification, appointment booking, SMS confirmation. Built with Twilio + Claude + PostgreSQL.

## Quick Start (5 minutes)

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set environment variables
```bash
export TWILIO_ACCOUNT_SID=your_account_sid
export TWILIO_AUTH_TOKEN=your_auth_token
export ANTHROPIC_API_KEY=your_claude_api_key
export GOOGLE_SERVICE_ACCOUNT_PATH=path/to/service_account.json
```

### 3. Run the server
```bash
python agent.py
```

Server starts on `http://localhost:8000`

### 4. Test inbound call
```bash
curl -X POST http://localhost:8000/inbound \
  -H "Content-Type: application/json" \
  -d '{
    "CallSid": "CA123abc",
    "From": "+1234567890",
    "To": "+0987654321",
    "CallStatus": "ringing",
    "AccountSid": "ACxxx"
  }'
```

Expected response:
```json
{
  "status": "report_ok",
  "decision": {
    "action": "book",
    "time_slot": "3:00 PM",
    "owner_escalate": false
  }
}
```

---

## How It Works

### 4-Stage Pipeline

```
INGEST (Stage 0)
├─ Receive inbound call via Twilio webhook
├─ Transcribe audio to text
└─ Return: call_sid, transcript, timestamp

ENRICH (Stage 1)
├─ Look up customer in CRM (optional)
├─ Load med spa context (services, pricing, staff)
├─ Check calendar availability
└─ Return: customer, context, available_slots

SCORE (Stage 2)
├─ Multi-turn conversation with Claude
├─ Extract intent (treatment, preferred time)
├─ Qualify customer (confidence score 0-1)
├─ Decide: book, escalate, or callback
└─ Return: decision, confidence, reasoning

REPORT (Stage 3)
├─ Book appointment on calendar (if decision = book)
├─ Send SMS confirmation
├─ Update CRM
├─ Fire webhooks (Google Sheets, Zapier)
├─ Log everything for compliance
└─ Return: outcome, cost
```

---

## Configuration (med spa example)

**File:** `configs/medspa_config.yaml`

```yaml
workflow: inbound_booking
use_case: medspa
from_number: "+1234567890"  # Your Twilio number

qualification_rules:
  - extract: [name, treatment, time]
  - check: calendar_availability
  - score: booking_readiness
  - action: book_if_ready OR callback

services:
  - name: Facial
    duration_minutes: 60
    price: 100
  - name: Massage
    duration_minutes: 90
    price: 150

integrations:
  calendar:
    type: google_calendar
    service_account_path: "creds/google-service-account.json"
    calendar_id: "medspa@example.com"

  sms:
    type: twilio
    account_sid: ${TWILIO_ACCOUNT_SID}
    auth_token: ${TWILIO_AUTH_TOKEN}

  webhook:
    - type: google_sheets
      sheet_id: "1abc...xyz"
      worksheet: "Bookings"
```

---

## Adding a New Use Case (No Code Changes)

To add a new use case (real estate, outbound, etc.):

1. **Copy config template:**
   ```bash
   cp configs/medspa_config.yaml configs/realestate_config.yaml
   ```

2. **Edit the new config:**
   ```yaml
   use_case: realestate
   workflow: inbound_booking

   services:
     - name: Property Viewing
       duration_minutes: 45
   ```

3. **Update prompts:** Edit the `prompts.system` section to match real estate language.

4. **Update escalation rules:** Adjust thresholds for different business logic.

5. **Test:** Call with new use case routing to verify it loads the correct config.

**That's it.** No code changes needed. The same infrastructure powers all use cases.

---

## Deployment

### Local Testing (Demo Mode)
```bash
python agent.py
# No API credentials needed, uses dummy responses
```

### Production (AWS, Railway, Heroku)

1. **Set environment variables** in your hosting platform
2. **Deploy code:**
   ```bash
   git push heroku main  # Or your deployment command
   ```
3. **Configure Twilio webhook:**
   - Go to Twilio Console → Phone Numbers
   - Set "Inbound Call" webhook to: `https://your-domain.com/inbound`

4. **Test with real call:**
   ```bash
   curl -X POST https://your-domain.com/inbound \
     -H "Content-Type: application/json" \
     -d '{...}'
   ```

---

## Monitoring

### View call logs
```bash
ls logs/
cat logs/CA123abc_20260418_120000.json
```

### Check Google Sheets
Your bookings are automatically appended to the Bookings worksheet.

### Monitor costs
The system logs Twilio + Claude cost for every call. Check `logs/` to calculate monthly spend.

---

## Troubleshooting

### Issue: "Config not found"
- Ensure `configs/medspa_config.yaml` exists
- Check use_case routing: the `To` number should map to a known use case

### Issue: "Transcription pending"
- In Phase 2, transcripts are captured asynchronously post-call
- Phase 3 will add real-time transcription with streaming

### Issue: Claude API error
- Check `ANTHROPIC_API_KEY` is set
- Check token usage hasn't exceeded quota

### Issue: Calendar booking fails
- Ensure Google service account JSON is valid
- Check calendar ID is correct and shared with service account

---

## Cost Breakdown (Monthly, Per Client)

| Service | Cost | Usage |
|---------|------|-------|
| Twilio Voice | £50–100 | ~500 calls at £0.10/min avg |
| Claude API | £30–80 | ~50k tokens per 100 calls |
| Google Calendar | Free | Unlimited API calls |
| Hosting (Railway) | £50 | 1 dyno |
| **Total** | **£130–230** | |

**Your margin at £1,500/mo retainer:** £1,270–1,370 profit per client per month.

---

## Next Steps

### Phase 3 (Advanced AI)
- Real-time qualification scoring (confidence-based auto-booking)
- Multi-turn conversation memory (remembers preferences across calls)
- Predictive no-show detection

### Phase 4 (Multi-Channel)
- WhatsApp messaging
- Email automation
- SMS two-way conversation

### Phase 5 (Multi-Brand)
- Deploy to 10+ clients simultaneously
- Revenue share model (system learns what works per client)

---

## Support

**Emergency (P1):** System down → Response within 4 hours  
**Urgent (P2):** Degraded performance → Response within 24 hours  
**Feature request (P3):** New workflows → Response within 5 days

Contact: [see SUPPORT_CONTACT.txt]
