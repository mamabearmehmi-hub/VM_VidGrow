# Voice Agent Platform — Phase 2

## Identity
AI voice receptionist system for med spas, real estate, outbound prospecting. Handles inbound/outbound calls, qualification, appointment booking, SMS follow-up. Config-driven (no code changes per use case).

## Stage
2: Core Build Foundation (Ingest → Enrich → Score → Report)

## Reference Knowledge
- ref/prompt_library.md — Conversation prompts (med spa, real estate, outbound)
- ref/integration_specs.md — API docs (Google Calendar, Twilio, Claude)
- ref/escalation_rules.md — Decision trees (book vs. escalate vs. follow-up)
- ref/use_case_templates.md — How to add new use case without code changes

## Constraints
**Will NOT:**
- Store PII beyond call metadata (transcript, decision, outcome)
- Call without explicit customer consent (outbound calls require opt-in)
- Book without calendar availability check
- Escalate without warm transfer context (caller name + intent)
- Proceed if config file missing or invalid

**Will escalate immediately to human if:**
- Customer expresses urgency or anger
- System detects multiple consecutive failed booking attempts
- Caller requests to speak to human
- Qualification logic encounters conflicting signals

**Rate limits:**
- Inbound: 100 concurrent calls (Twilio tier)
- Outbound: 50 calls/day (start, scale as needed)
- Claude API: Monitor token spend, alert if >£500/mo per client

## Active Decisions

**2026-04-18: Started voice agent platform**
- Rationale: Multi-use-case architecture (60% reusable infra, 30% config rules, 10% AI prompts)
- Priority: Med spa first (lowest complexity, 3-week build)
- Stack: Twilio + Anthropic SDK + PostgreSQL (full control)
- Decision: Skip healthcare Phase 1 (HIPAA complexity); focus med spa MVP

## Memory / Persistent Context
- First customer: [awaiting med spa RFP acceptance]
- Cost validation: Twilio £50–100/mo, Claude £30–80/mo, hosting £50, maintenance £400 = £530–630/mo
- Pricing: Med spa Phase 2 = £4,000 setup + £1,500/mo retainer
- Target margin: £600–900/mo (infrastructure + 30% rules cost)

## Success Criteria
✓ Works end-to-end: call → transcribe → Claude → book/escalate → SMS  
✓ All integrations functional (Google Calendar, SMS, error recovery)  
✓ Config-driven (no code changes to add new use case)  
✓ Demo calls succeed for med spa (3–5 sample scenarios)  
✓ Audit logging captures transcript, decision, outcome, cost per call  
✓ README: "How to add use case in <2 hours without touching code"
