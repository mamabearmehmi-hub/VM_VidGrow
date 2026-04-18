# Escalation Rules — Decision Tree

Defines when agent books, offers callback, or escalates to human.
Applies across all use cases unless overridden in use-case config YAML.

---

## Decision Hierarchy (priority order)

```
1. ESCALATE immediately if:
   - caller says "manager", "owner", "speak to someone", "human", "real person"
   - caller expresses anger, frustration, urgency
   - system error prevents booking (fail-safe)
   - caller mentions legal, compliance, or dispute

2. CALLBACK if:
   - caller is uncertain about service or time
   - caller says "call me back", "I'll have to check"
   - confidence score 0.4–0.79
   - after-hours call

3. BOOK if:
   - caller confirms service + time slot
   - confidence score >= 0.8
   - calendar slot is available
   - no escalation signals detected
```

---

## Confidence Score Thresholds

| Score Range | Action   | Trigger |
|-------------|----------|---------|
| >= 0.8      | BOOK     | Confirmed service + time |
| 0.4–0.79    | CALLBACK | Uncertain or needs more info |
| < 0.4       | ESCALATE | Low confidence or escalation signal |
| 0.0         | ESCALATE | Explicit human request or system error |

---

## Escalation Signals (text patterns)

Agent monitors Claude response intent for these signals:
- `escalate: true` → warm transfer immediately
- `needs_callback: true` → queue callback, send SMS
- `confirmed: false` + `time_preference: null` → low confidence → callback

---

## Escalation Protocol

### Warm Transfer (during live call)
1. Agent says: "One moment please, let me get [owner_name] for you."
2. Call transferred to `owner_phone` in config
3. Agent logs: call_sid, transcript, reason for escalation
4. SMS sent to owner: "Escalated call from {number} re: {reason}"

### After-Hours Escalation
1. Agent says after-hours message (see prompt_library.md)
2. Callback queued for next business day
3. SMS sent: "Thanks for calling! We'll call you back first thing tomorrow."

### System Error Escalation
1. `error_recovery.fallback_score()` returns `decision.action = 'escalate'`
2. Agent SMS: "Sorry — we had a technical issue. We'll call you right back."
3. Error logged to `logs/errors_YYYYMMDD.json` with stage + reason

---

## Follow-Up Rules (post-call)

| Trigger             | Delay   | Action |
|---------------------|---------|--------|
| booking_confirmed   | 24h     | Reminder SMS |
| no_booking (callback)| 4h    | "Still want to book?" SMS |
| no_show             | 2h post-appt | Reschedule offer SMS |
| escalated           | Immediate | Owner notification SMS |

---

## Override Per Use Case

Add to use-case config YAML to override:
```yaml
escalation_rules:
  - condition: custom_condition
    action: book | callback | escalate
    reason: human-readable reason string
```
