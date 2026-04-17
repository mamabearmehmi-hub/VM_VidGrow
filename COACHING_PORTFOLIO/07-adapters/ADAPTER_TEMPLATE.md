---
name: Client Adapter Template
type: template
version: 1.0.0
status: canonical
audience: [All]
industry: [all]
level: [intermediate, advanced]
provenance: created/2026-04-17
prerequisites: [CANONICAL_DOCTRINE.md, DEPTH_MODEL.md]
success_metrics: "Coach can create a working adapter for any client in 2 hours; adapter applies canonical content to client's domain without modification"
tags: [curriculum-design, client-customization, governance, adapter-pattern]
owner: V
created: 2026-04-17
updated: 2026-04-17
review_by: 2026-07-17
---

# Client Adapter Template

An **adapter** is a thin customisation layer that sits on top of canonical content. It does NOT modify canonical files. Instead, it provides a translation layer: "Here's how Canonical Principle X applies to YOUR firm's processes, terminology, and constraints."

This template enables coaches to deliver client-specific training without forking content or creating maintenance debt.

---

## What Is an Adapter?

**Canonical Content** (immutable):
- "Design a deterministic decision tree"
- "Classify transactions using rules"
- "Log every decision for audit"

**Adapter** (client-specific, thin):
- "Here's how Schroders does classification: check fund code, then NAV sync status, then FCA reporting flag"
- "Schroders calls it 'NAV Gate,' not 'Decision Tree'"
- "Schroders logs to SMCR audit trail, not generic 'decision log'"
- "Schroders has 15 minutes to respond; other clients have 1 hour"

**Result:** Canonical content stays clean. Client gets their language, processes, constraints.

---

## Adapter Structure

```
adapter_[client_slug]/
├─ ADAPTER.md                    (this file — the adapter manifest)
├─ vocabulary.md                 (term mappings: canonical → client language)
├─ processes.md                  (client's real workflows as examples)
├─ regulatory.md                 (client-specific compliance constraints)
├─ assessment_modifications.md   (how to adapt rubrics for this client)
├─ kill_criteria.md             (client-specific hard stops)
└─ delivery_plan.md             (sessions, timing, success metrics for this engagement)
```

---

## Adapter Manifest (This File)

Every adapter starts with this header + sections.

### Header Information

```yaml
---
name: [Client Name] Coaching Program Adapter
type: adapter
version: 1.0.0
status: [experimental | promoted | canonical]
client_name: [Legal name]
industry: [asset-management | fintech | healthcare | operations]
client_contact: [Name + email]
engagement_type: [Level 2 Foundation | Level 3 Practice | Full 1–4 progression]
start_date: YYYY-MM-DD
estimated_duration: [weeks]
engagement_value: [£ or $]
owner: [Coach name]
created: YYYY-MM-DD
updated: YYYY-MM-DD
review_by: YYYY-MM-DD
success_metrics: [Observable outcome: e.g., "NAV reporting time reduced from 3 days to 4 hours"]
---
```

### 1. Client Context

**Client Name & Industry**
- Legal name: [Full registered name]
- Industry sector: [Asset Management | Fintech | Healthcare | SaaS | Other]
- Size: [# of employees, annual revenue if public]
- Primary contact: [Name, role, email]
- Decision maker: [Name, role, approval authority]

**Current Pain Point**
- Process: [Which workflow is broken?]
- Symptom: [Time, error rate, compliance risk]
- Impact: [Cost, revenue, regulatory exposure]
- Success outcome: [Measurable target, e.g., "reduce manual work by 60%"]

**Example:**

| Field | Value |
|-------|-------|
| **Client** | Schroders plc (Asset Management) |
| **Contact** | Todd (Finance Lead) |
| **Pain Point** | NAV reporting: 3 days manual, error rate 2%, FCA audit risk |
| **Success** | 4-hour AI-assisted + 2-hour review = 6 hours total; error rate <0.5% |

---

### 2. Courses Included (Canonical → Adapter)

List which canonical courses/modules apply to this client. For each, state:
- **Canonical Course:** Name (e.g., "Deterministic Process Design")
- **Client Relevance:** Why? (e.g., "NAV reporting is a 3-stage decision process")
- **Entry Level:** Where to start? (e.g., "Level 2 Foundation — they have 2+ years domain experience")
- **Time Budget:** How many hours? (e.g., "6 hours foundation + 8 hours practice = 14 hours total")

**Example:**

| Canonical Course | Client Application | Entry Level | Hours |
|---|---|---|---|
| Deterministic Process Design | NAV reporting workflow | Level 2 | 6 |
| Decision Tree Rules & Gates | FCA compliance gates | Level 2 | 4 |
| SMCR Audit Trail (FS) | NAV decision logging | Level 3 | 6 |
| Prompt Engineering | Automating data enrichment | Level 2 | 6 |
| **Total** | | | 22 |

---

### 3. Vocabulary Overrides (Canonical ↔ Client Language)

Every firm has internal jargon. This section maps canonical terms to client language. Coaches use this to speak the client's language without changing canonical definitions.

**Format:**

```
Canonical Term | Client Term | Definition | Used In
--- | --- | --- | ---
Decision Gate | NAV Gate | A yes/no rule that determines if process proceeds | Prompt Engineering, Process Design
Classification Rule | Fund Type Selector | Rule set to bucket funds by regulatory category | Deterministic Process Design
Audit Trail | SMCR Log | Immutable record of who, what, when, why | All FS courses
Rollback | Manual NAV Override | Process to correct erroneous AI output | NAV Reporting Workflow
```

**Key Rules:**
- Never modify canonical definitions; only MAP external terms
- If canonical term has no client equivalent, use canonical term + brief explanation first mention
- Coaches should reference this file in session slides (e.g., "In Schroders language, we call this a 'NAV Gate'")

**Example (Schroders):**

```
Canonical Term | Schroders Term | Definition | Context
--- | --- | --- | ---
Deterministic Decision Tree | NAV Logic Flow | Step-by-step process to compute fund NAV | NAV Reporting
Decision Gate | FCA Flag Check | Rule that stops process if regulatory requirement unmet | Compliance checks
Hallucination | Data Invention | AI makes up data (e.g., fund price) instead of looking it up | Prompt Engineering constraints
Audit Trail | SMCR Audit Log | Immutable record: AI prompt, inputs, outputs, timestamp, human reviewer | Compliance logging
```

---

### 4. Regulatory Overlay (Client-Specific Compliance)

List regulatory constraints beyond canonical teaching. For each:
- **Regulation/Policy:** Name + citation (e.g., "FCA SMCR 4.2.1")
- **What It Requires:** [Constraint in plain English]
- **Impact on Coaching:** [Which courses? What must we add?]

**Example (Schroders — Asset Management / FCA-regulated):**

```
Regulation | Requirement | Impact on Coaching
--- | --- | ---
FCA SMCR 4.2.1 | Every material decision must be logged (who, what, when, why) | SMCR audit trail mandatory in Level 3. All AI prompts must emit decision logs.
FCA Consumer Duty | Client communications must be fair and not misleading | NAV figures must be verified before publication. No estimated/provisional NAV in client-facing reports.
GDPR | Personal data must be pseudonymized in logs | SMCR logs must not contain customer names; use IDs instead.
Firm Policy: 4-Hour NAV Deadline | NAV must be available by 2 PM for reporting | Session teaches prompt sequencing to meet this hard deadline.
```

---

### 5. Process Examples (Client's Real Workflows)

Coaches teach using client's actual processes, not hypothetical examples. This section lists which processes to use as running examples throughout the program.

**Format:**

```
Process Name | Current State | Teaching Use | Data Available?
--- | --- | --- | ---
NAV Reporting | 3 days manual | Level 2 example (process flow) + Level 3 capstone (design improvement) | Yes (anonymized)
Fund Compliance Check | Rules-based, 5 hours/week | Level 2 example (decision gates) | Yes (demo data)
Client Commentary | Templated prose, 2 hours/fund | Level 3 example (LLM + audit trail) | Anonymized version available
```

**Key Rules:**
- Real data preferred; if confidential, use anonymized versions
- Each major course should have 1–2 client process examples
- Coaches walk through step-by-step: "Here's how Schroders does NAV reporting today. Here's what breaks down."
- Show before/after: "Here's the risk. Here's the redesign. Here's the audit trail."

---

### 6. Kill Criteria Additions (Beyond Canonical)

Canonical content has universal "kill criteria" (e.g., "never make trading recommendations"). Clients may add firm-specific hard stops.

**Format:**

```
Kill Criterion | Reason | Escalation Path
--- | --- | ---
Do not use live market data in training | Live data introduces uncontrollable variables; client liability if data is stale | Escalate to Chief Risk Officer
Do not output fund prices without 2-person verification | FCA audit requirement | Log to SMCR; escalate to V if override requested
Do not log customer IDs in decision trails | GDPR; PII exposure | Redact IDs; use pseudonym + lookup table
Do not train on post-2024 regulatory guidance | Not yet internally vetted | Escalate to Compliance; will be reviewed in Q2 2026 upgrade
```

**Usage by Coach:**
- Before session 1: "Here are 5 hard stops. If you hit one, stop and escalate per this table."
- Built into rubrics: "If capstone violates kill criteria X, score is 0/4 regardless of other quality."

---

### 7. Assessment Modifications (Adapting Rubrics)

Canonical rubrics are generic. Client adapters may require different evidence formats or success criteria.

**Example: Level 2 Applied Task — Schroders**

**Canonical Rubric:**
```
Criterion | Novice (1) | Intermediate (2) | Proficient (3) | Expert (4)
--- | --- | --- | --- | ---
Process Clarity | Steps unclear | Most steps clear | All steps clear | All steps clear; sequence justified
Decision Gates | No gates | 1–2 gates | 2–3 gates, labeled | 3+ gates, labeled, with trade-off explanation
Audit Trail | None | Informal notes | Log template applied | Log with reasoning + escalation paths
```

**Schroders Adapter (Modification):**
```
Criterion | Novice (1) | Intermediate (2) | Proficient (3) | Expert (4)
--- | --- | --- | --- | ---
Process Clarity | Steps unclear | Most steps clear | All steps clear | All steps clear; sequence justified; timing included
Decision Gates | No gates | 1–2 gates | 2–3 gates, labeled with FCA rule | 3+ gates, labeled, FCA rule cited, with trade-off explanation
SMCR Audit Trail | None | Informal notes | SMCR log template applied | SMCR log with who/what/when/why; no PII; escalation documented
**NAV Timing** | **n/a** | **Process takes >4h** | **Process takes 3–4h** | **Process takes <3h; <2% error rate**
```

**Key Difference:** Schroders adds a "NAV Timing" criterion (business outcome) and requires SMCR format (regulatory).

---

### 8. Delivery Format & Session Plan

State how this program will be delivered.

**Format Options:**
- In-person workshops (location, duration)
- Online live sessions (time zone, cohort size)
- Hybrid (e.g., 2 in-person weeks + 4 online sessions)
- Asynchronous (pre-recorded lessons + 1:1 office hours)

**Schedule Template:**

```
Module | Canonical Content | Client Example | Format | Duration | Cohort Size | Dates
--- | --- | --- | --- | --- | --- | ---
Foundation 1: Process Design | Deterministic Decision Trees | NAV Reporting | Live online | 2 hrs | 8 learners | Week 1 Tue 10:00 GMT
Foundation 2: Decision Gates | If-Then Rules | FCA Compliance Checks | Live online | 2 hrs | 8 learners | Week 1 Thu 10:00 GMT
Practice 1: Prompt Engineering | Structured Prompts | Data Enrichment for NAV | Hybrid (1 in-person + 1 online) | 4 hrs | 8 learners | Week 3 Mon–Tue
Practice 2: SMCR Audit Trail | Decision Logging | NAV Decision Log Design | Live online + async homework | 6 hrs | 8 learners | Week 4–5
Capstone: NAV Redesign | Full process improvement | Redesign NAV reporting end-to-end | In-person + async feedback | 8 hrs | 4 learners (cohort split) | Week 6–7
```

**Coaching Team & Roles:**
- **Lead Coach:** [Name] (primary instructor)
- **Subject Matter Expert:** [Client's expert] (validates real-world examples)
- **Reviewer:** [V or named reviewer] (signs off on assessments, escalations)

---

### 9. Success Metrics (Observable Outcomes)

Define what success looks like FOR THIS CLIENT. Not generic ("learners gain knowledge") but specific, measurable, within their control.

**Format:**

```
Metric | Baseline | Target | Timeline | Owner | How Measured
--- | --- | --- | --- | --- | ---
NAV reporting time | 3 days/month | 4 hours/month | End of Week 7 | Todd | Time tracking (Jira/calendar)
NAV error rate | 2% | <0.5% | End of Week 7 | Risk team | Audit trail comparison vs. manual
SMCR audit compliance | Manual logs, incomplete | Automated SMCR logs, 100% complete | End of Week 7 | Compliance | Spot check of 10 decisions
Team readiness | 0 trained | 8 trained + 1 subject matter expert | End of Week 7 | Todd | Capstone project evaluation
Client confidence | Unknown | ≥80% would recommend | 2 weeks post-engagement | Todd | NPS survey
```

**Key Rule:** Metrics are measurable, owned by client, reported back 30 days post-engagement.

---

## Instructions for Coaches

### Before First Session

1. **Read this adapter** (full file, 15 min)
2. **Read canonical courses** referenced in Section 2 (1–2 hours)
3. **Meet client's SME** (1:1, 30 min) — confirm vocabulary, process details, kill criteria
4. **Prepare client-specific examples** (2 hours) — create slides with their processes
5. **Review vocabulary** with client (email, 5 min) — confirm you've got their language right

### During Sessions

1. **Open vocabulary.md** — pronounce client terms correctly from day 1
2. **Use process.md examples** — "Let's walk through how Schroders does NAV reporting TODAY. See this gate? That's where AI will help."
3. **Check kill criteria** before demos/exercises — "Remember, we don't use live market data. Here's why."
4. **Modify assessments per Section 7** — when grading capstone, apply client-specific rubric

### After Sessions

1. **Log decisions to SMCR trail** (FS clients only) — "Coach trained Todd on deterministic process design, Nov 1 2–4 PM, intent: improve NAV speed and compliance"
2. **Update delivery_plan.md** — track actual vs. planned timing
3. **Note issues** in `issues/[date]-[client].md` — gaps, vocabulary corrections, kill criteria additions
4. **Report outcomes** 30 days post-engagement — show metrics from Section 9

---

## Instructions for Clients

### What You Customize

You own these files in your adapter folder:

1. **vocabulary.md** — Add terms we missed. Update mapping as language evolves.
2. **processes.md** — Add new processes as they emerge. Keep examples current.
3. **kill_criteria.md** — Add regulations, policies, hard constraints.
4. **delivery_plan.md** — Track your team's progress, reschedule sessions, update timelines.
5. **regulatory.md** — Update as compliance changes (new FCA rule, firm policy change).

### What You DON'T Change

- Canonical course content (e.g., do NOT edit CANONICAL_DOCTRINE.md or DEPTH_MODEL.md)
- Core rubrics (use adapter rubric modifications only, in Section 7)
- Coach-delivered lessons (coach owns slide deck + delivery)

### When to Escalate to V

- Kill criterion violated by learner (e.g., learner uses live data despite policy) → V decides if override is valid
- Regulatory interpretation dispute (e.g., "Does this design meet SMCR?") → V consults with Client Compliance
- Adapter needs major change (e.g., new regulatory requirement that reshapes course) → V updates adapter + client signs off
- Client satisfaction <70% at end of engagement → V 1:1 debrief + root cause analysis

---

## Change Log

Every time this adapter is updated, log the change:

```
[YYYY-MM-DD] [author] [change-type]
Reason: [1-line reason]
Evidence: [client feedback, new regulation, etc.]
Change: [what changed]
```

**Example:**

```
[2026-04-20] [Coach] [updated] vocabulary.md
Reason: Client clarified NAV Gate terminology; different from initial intake
Evidence: Schroders Team meeting, 2026-04-20, attendees: Todd + 3 team members
Change: Renamed "FCA Flag Check" → "NAV Eligibility Gate"; added definition

[2026-05-01] [Client Compliance] [added] kill_criteria.md
Reason: FCA published new guidance on portfolio concentration limits
Evidence: FCA letter, received 2026-04-30; Compliance review meeting, 2026-05-01
Change: Added criterion: "Do not use pre-May-2026 concentration rules without client sign-off"
```

---

## Files to Deliver with This Adapter

When sending adapter to client:

- [ ] ADAPTER.md (this file)
- [ ] vocabulary.md (term mappings)
- [ ] processes.md (running examples)
- [ ] regulatory.md (compliance constraints)
- [ ] assessment_modifications.md (client-specific rubrics)
- [ ] kill_criteria.md (hard stops)
- [ ] delivery_plan.md (session schedule, dates, owners)
- [ ] README.md (quick-start for client: "How to use this adapter")

---

## Quick-Start Checklist (For Coaches Creating a New Adapter)

- [ ] Client metadata filled (name, contact, pain point, success outcome)
- [ ] Canonical courses identified (which 2–3 courses apply?)
- [ ] Entry level confirmed (where do they start? Level 1, 2, or 3?)
- [ ] Vocabulary mapped (canonical ↔ client terms)
- [ ] 3–5 real processes identified (what will we use as running examples?)
- [ ] Kill criteria reviewed (are there hard stops beyond canonical?)
- [ ] Rubrics adapted (are canonical rubrics appropriate, or need client-specific criteria?)
- [ ] Delivery plan drafted (dates, times, cohort size, format)
- [ ] Success metrics defined (observable, client-owned outcomes)
- [ ] Client reviewed adapter (email: "Here's how we'll customize for you — OK?")
- [ ] Coach + SME 1:1 completed (confirmed vocab, processes, timeline)
