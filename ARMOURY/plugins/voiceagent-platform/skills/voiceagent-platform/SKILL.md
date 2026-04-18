---
name: voiceagent-platform
description: Deploy AI voice receptionist for med spa, real estate, outbound prospecting. Config-driven — no code changes per use case. Phase 2 production-ready platform.
---

# Voice Agent Platform — Deploy Skill

## What This Is

Modular AI voice receptionist. One codebase, multiple use cases via YAML config.

**Architecture (60/30/10):**
- 60% — Shared infrastructure (`stages/`, `common/`, `integrations/`)
- 30% — Use-case config (`configs/*.yaml`)
- 10% — Claude prompts (in config YAML)

**Location:** `ARMOURY/01_CLIENT_SYSTEMS/voiceagent-platform/`

---

## When Called

Use this skill when:
- Starting a new voice agent client engagement
- Customising platform for a new use case
- Onboarding a client onto the platform
- Debugging a deployed platform

---

## Step 1: Identify Use Case

Ask or check project context:

| Use Case | Config Template | Complexity |
|---|---|---|
| Med Spa | `configs/medspa_config.yaml` | Low — start here |
| Real Estate | `configs/realestate_config.yaml` | Medium |
| Outbound Prospecting | `configs/outbound_config.yaml` | Medium |
| Healthcare | Requires HIPAA review first | High |

---

## Step 2: Copy Platform to Client Workspace

```bash
cp -r ARMOURY/01_CLIENT_SYSTEMS/voiceagent-platform/ ~/[client-name]-voiceagent/
cd ~/[client-name]-voiceagent/
```

---

## Step 3: Customise Config (No Code Changes)

Edit `configs/medspa_config.yaml` (or copy for new use case):

```yaml
use_case: medspa              # change per client
from_number: "+441234567890"  # client's Twilio number
owner_phone: "+447911999999"  # owner's cell for escalations

services:
  - name: Facial
    duration_minutes: 60
    price: 100
  # Add client's actual services here

integrations:
  sms:
    account_sid: ${TWILIO_ACCOUNT_SID}
    auth_token: ${TWILIO_AUTH_TOKEN}
    from_number: "+441234567890"
  webhook:
    - type: google_sheets
      sheet_id: "CLIENT_SHEET_ID"
      worksheet: "Bookings"
```

---

## Step 4: Set Environment Variables

Create `.env` (never commit):
```bash
TWILIO_ACCOUNT_SID=ACxxx...
TWILIO_AUTH_TOKEN=your_token
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_SERVICE_ACCOUNT_PATH=./creds/google-service-account.json
```

---

## Step 5: Test Locally

```bash
pip install -r requirements.txt
python agent.py

# In second terminal:
curl -X POST http://localhost:8000/inbound \
  -H "Content-Type: application/json" \
  -d @demo/sample_call_medspa_1.json
```

Expected response:
```json
{"status": "report_ok", "decision": {"action": "book", "time_slot": "3:00 PM"}}
```

---

## Step 6: Deploy to Production

```bash
# Heroku
heroku create [client-name]-voiceagent
heroku config:set TWILIO_ACCOUNT_SID=... TWILIO_AUTH_TOKEN=... ANTHROPIC_API_KEY=...
git push heroku main

# Railway
railway init && railway up
railway env set TWILIO_ACCOUNT_SID=...
```

Configure Twilio webhook: `https://[your-domain]/inbound`

---

## Adding a New Use Case (No Code Changes)

```bash
cp configs/medspa_config.yaml configs/realestate_config.yaml
# Edit: use_case, services, prompts, escalation rules
# Done. No Python changes needed.
```

---

## Files to Never Modify

- `agent.py` — orchestrator, read-only
- `stages/` — pipeline stages, read-only
- `common/` — shared utils, read-only

**Only touch:** `configs/*.yaml` and `ref/*.md`

---

## Cost per Client (Monthly)

| Service | Cost |
|---|---|
| Twilio Voice | £50–100 |
| Claude API | £30–80 |
| Hosting (Railway) | £50 |
| **Total** | **£130–230** |

**Margin at £1,500/mo retainer:** £1,270–1,370/mo

---

## Support SLA

- P1 (system down): 4-hour response
- P2 (degraded): 24-hour response
- P3 (feature): 5-day response

Contact: vaishalimehmi@yahoo.co.uk | See `SUPPORT_CONTACT.txt`
