# Setup Guide — Voice Agent Platform Phase 2

**Complete step-by-step setup for med spa AI receptionist.**

---

## Prerequisites

- Python 3.10+
- Twilio account with phone number
- Claude API key (Anthropic)
- Google account with Calendar

**Time to setup:** 30 minutes

---

## Step 1: Create Twilio Account & Phone Number

1. Go to [twilio.com](https://twilio.com)
2. Sign up / Log in
3. Go to **Console** → **Phone Numbers** → **Get a Number**
4. Select a local number (med spa location)
5. Copy your **Account SID** and **Auth Token** from Dashboard

---

## Step 2: Get Claude API Key

1. Go to [console.anthropic.com](https://console.anthropic.com)
2. Sign up / Log in
3. Navigate to **API Keys**
4. Click **Create Key**
5. Copy the key (treat it like a password)

---

## Step 3: Google Calendar Setup

### For Demo (Skip HIPAA)
- Use your personal Google Calendar (no auth needed, uses hardcoded slots)

### For Production (HIPAA-Safe)
1. Create a Google Cloud Project
2. Enable Calendar API
3. Create Service Account with Calendar permission
4. Download service account JSON
5. Share med spa calendar with service account email

---

## Step 4: Clone & Install

```bash
# Clone repo
git clone <repo-url> voiceagent-platform
cd voiceagent-platform

# Install dependencies
pip install -r requirements.txt

# Create .env file
touch .env
```

---

## Step 5: Configure Environment

**Edit `.env`:**
```bash
TWILIO_ACCOUNT_SID=ACxxx...
TWILIO_AUTH_TOKEN=your_auth_token
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_SERVICE_ACCOUNT_PATH=./creds/google-service-account.json
```

---

## Step 6: Configure Med Spa Details

**Edit `configs/medspa_config.yaml`:**
```yaml
use_case: medspa
from_number: "+1234567890"  # Your Twilio number
owner_phone: "+1234567890"  # Owner's cell for escalation

services:
  - name: Facial
    duration_minutes: 60
    price: 100
  # Add more services...

integrations:
  sms:
    account_sid: ${TWILIO_ACCOUNT_SID}
    auth_token: ${TWILIO_AUTH_TOKEN}
    from_number: "+1234567890"

  webhook:
    - type: google_sheets
      sheet_id: "YOUR_SHEET_ID"  # From URL: docs.google.com/spreadsheets/d/SHEET_ID
      worksheet: "Bookings"
```

---

## Step 7: Run Local Demo

```bash
python agent.py
```

Output:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

---

## Step 8: Test with Demo Call

**In another terminal:**
```bash
curl -X POST http://localhost:8000/inbound \
  -H "Content-Type: application/json" \
  -d '{
    "CallSid": "CA123abc",
    "From": "+1555012345",
    "To": "+1234567890",
    "CallStatus": "ringing",
    "AccountSid": "ACxxx"
  }'
```

**Expected response:**
```json
{
  "status": "report_ok",
  "decision": {
    "action": "book",
    "time_slot": "3:00 PM"
  }
}
```

---

## Step 9: Configure Twilio Webhook

1. Go to Twilio Console → Phone Numbers → Your number
2. Under **Voice**, set **Inbound Call** webhook to:
   ```
   https://YOUR_DOMAIN/inbound
   (where YOUR_DOMAIN = your deployed server)
   ```
3. Save

---

## Step 10: Deploy to Production

### Option A: Heroku
```bash
heroku create your-medspa-bot
heroku config:set TWILIO_ACCOUNT_SID=...
heroku config:set TWILIO_AUTH_TOKEN=...
heroku config:set ANTHROPIC_API_KEY=...
git push heroku main
```

### Option B: Railway
```bash
railway init
railway up
railway env set TWILIO_ACCOUNT_SID=...
# ... set other env vars
```

### Option C: AWS Lambda
- Use AWS API Gateway + Lambda with this code
- Update Twilio webhook to API Gateway endpoint

---

## Step 11: Test with Real Call

1. Call your Twilio number
2. Speak naturally: "Hi, I'd like to book a facial appointment"
3. AI will:
   - Transcribe your speech
   - Ask clarifying questions
   - Offer available times
   - Book or callback

4. Check Google Sheets → Bookings tab to see the result

---

## Verification Checklist

- [ ] Twilio number receives inbound calls
- [ ] Claude API processes conversations
- [ ] Google Calendar shows available slots
- [ ] SMS confirmations send to caller
- [ ] Google Sheets updates with bookings
- [ ] Logs appear in `logs/` directory
- [ ] Error logs are clean (no exceptions)

---

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| "Config not found" | Check `configs/medspa_config.yaml` exists |
| Twilio error "Invalid request URL" | Webhook URL must be public HTTPS |
| Claude API error "Invalid API key" | Check key in ANTHROPIC_API_KEY |
| Calendar booking fails | Service account needs Calendar permission |
| SMS not sending | Twilio account needs SMS credits |

---

## Next: Phase 3 & Beyond

After verifying Phase 2:

1. **Phase 3:** Advanced AI qualification (confidence-based auto-booking)
2. **Phase 4:** Multi-channel (WhatsApp, email, SMS)
3. **Phase 5:** Multi-brand (manage 10+ clients)

See ROADMAP.md for timeline.

---

## Support

Questions? See SUPPORT_CONTACT.txt or check logs for error details.
