---
name: voiceagent-deploy
description: Quick-deploy voice agent for a specific client. Copies platform, customises config, deploys. Use after voiceagent-platform skill for hands-on setup.
---

# Voice Agent Deploy — Client Setup

When called with a client name and use case, execute these steps:

1. **Copy platform files** to new client directory
2. **Read existing config** from `configs/[use_case]_config.yaml`
3. **Ask V for:** client name, Twilio number, services list, Google Sheet ID
4. **Generate customised config** with client specifics
5. **Generate `.env.example`** (no real keys)
6. **Confirm handover checklist** from `SUPPORT_CONTACT.txt`

Platform lives at: `ARMOURY/01_CLIENT_SYSTEMS/voiceagent-platform/`

For full deployment guide: use `voiceagent-platform` skill.
