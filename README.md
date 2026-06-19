# VM_VidGrow — Vaishali Mehmi's Builder ARMOURY

Personal workspace and AI consulting delivery system for [Process Pro AI & Automation Solutions](https://processproai.com).

## What's Here

| Folder | Contents |
|--------|----------|
| `ARMOURY/` | Production-grade AI agent systems and client deliverables |
| `ARMOURY/01_CLIENT_SYSTEMS/voiceagent-platform/` | Voice AI agent platform (medspa, real estate, outbound) |
| `.claude/` | Speaking kit, daily scripts, thought leadership assets |

## Key Systems

**Voice Agent Platform** — Inbound/outbound voice AI with 4-stage pipeline (ingest → enrich → score → report). Configurable per vertical. Ships with offline demo mode.

**ConsultOS** — AI-native consulting OS with discovery engine, scoring, and client delivery infrastructure.

**Speaking & Content System** — Daily 10-min scripts, AI thought leadership positioning, revenue flywheel.

## Stack

- Python 3.11+ (agent pipelines)
- Claude API (Anthropic)
- Google Calendar / Gmail / Drive integrations
- YAML-based vertical configs

## Structure Convention

All agents follow the 4-stage pipeline pattern:

```
agent/
├─ stages/00_ingest/
├─ stages/01_enrich/
├─ stages/02_score/
├─ stages/03_report/
├─ ref/          ← buyer-editable knowledge base
├─ demo/         ← offline mode, no API keys needed
└─ runs/         ← immutable audit trail
```

## Contact

Vaishali Mehmi — vaishalimehmi@yahoo.co.uk  
Target: £20k/month · Consulting · Teaching · Products
