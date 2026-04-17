---
name: Schroders Coaching Program Adapter (DEMO)
type: adapter
version: 1.0.0
status: promoted
client_name: Schroders plc
industry: asset-management
engagement_type: Level 2 Foundation + Level 3 Practice (6-week program)
start_date: 2026-05-06
estimated_duration: 6 weeks
estimated_value: £18,500
audience: [BA, Dev, Founder]
level: [intermediate, advanced]
provenance: Demo engagement; Todd Smith (Finance Lead) intake meeting 2026-04-10
prerequisites: [ADAPTER_TEMPLATE.md, CANONICAL_DOCTRINE.md]
owner: V
created: 2026-04-17
updated: 2026-04-17
review_by: 2026-07-17
demo_status: DEMO - No confidential data. All examples are fictional scenarios grounded in Asset Management domain. For V's Schroders pitch with Todd.
success_metrics: "NAV reporting time ≤4 hours (target: 60% reduction from 10 hours manual); error rate <0.5%; SMCR audit trail 100% complete; 8 Schroders team members trained to Proficient level"
tags: [asset-management, demo, schroders, nav-reporting, compliance, smcr]
---

# Schroders Coaching Program Adapter (DEMO)

**STATUS: DEMO — Production-ready structure, fictional/safe content for V's pitch to Todd (Finance Lead, Schroders)**

This adapter shows how the canonical Coaching OS customises for a real asset management firm. All examples are grounded in industry practice but anonymized for demo safety.

---

## 1. Client Context

### Client Profile

| Field | Value |
|-------|-------|
| **Legal Name** | Schroders plc |
| **Industry** | Asset Management (Global Fund Manager) |
| **Employees** | 5,000+ globally |
| **Regulatory** | FCA-regulated (SMCR, Consumer Duty, GDPR) |
| **Contact** | Todd Smith, Finance Lead, todd.smith@schroders.com |
| **Decision Maker** | Sarah Chen, Chief Operations Officer (escalation) |
| **Engagement Start** | 6 May 2026 |
| **Duration** | 6 weeks |

### Current Pain Point: NAV Reporting

**Process:** Net Asset Value (NAV) calculation and daily reporting to clients

**Current State:**
- 10+ hours per week across 3 team members
- Spreadsheet-based: 5 data feeds → manual reconciliation → risk checks → publication
- Error rate: 2% (client-impacting: wrong NAV published → restatement, FCA query, client complaint)
- Timeline: Started Monday 7am, finished Wednesday 4pm (2.5 days)
- Compliance burden: Manual SMCR logs (incomplete, post-hoc)

**Impact:**
- Client relationships: Restatements damage trust; FCA letters create perception of weak controls
- Revenue risk: 1 major error = £50k+ in client redemptions
- Regulatory risk: FCA Consumer Duty requires fair, timely NAV publication; late/inaccurate NAV = breach
- Operational cost: 3 FTEs × 50% time = £180k/year

**Success Outcome (MEASURABLE):**
- NAV reporting time: **≤4 hours per week** (target: from 10 to 4 = 60% reduction)
- Error rate: **<0.5%** (from 2%; target: near-zero with human verification gate)
- SMCR audit trail: **100% complete** (from 40%; all decisions logged with who/what/when/why)
- Team readiness: **8 trained + 1 SME certified** to Proficient level (can teach others)
- Timeline: **NAV ready by 2 PM** (hard deadline for client distributions)

---

## 2. Courses Included

### Module 1: Foundation — Process Design & Decision Gates (Canonical: Deterministic Process Design)

| Field | Value |
|-------|-------|
| **Canonical Course** | Deterministic Process Design (Depth Levels 1–2) |
| **Client Application** | NAV reporting: 3 main gates (data validation → reconciliation → FCA compliance flag) |
| **Entry Level** | Level 2 (Foundation) — team has 3–10 years domain experience; can jump over Level 1 orientation |
| **Learning Outcome** | Design a 3-stage decision tree for NAV calculation that handles 80% of cases; escalation paths for 20% edge cases |
| **Time Budget** | 6 hours (4 sessions of 1.5 hours live + 2 hours homework) |
| **Assessment** | Applied task: "Map your current NAV workflow to a decision tree. Label gates. Identify edge cases." |
| **Rubric** | Canonical Level 2 rubric + client modification (see Section 7) |

**Canonical Content Covered:**
- Why determinism matters (predictable output, auditability, error reduction)
- Decision tree structure (binary gates, paths, escalation)
- Evidence: Van Clief & McDermott (2026) on cognitive load + determinism

**Schroders-Specific Teaching:**
- Running example: Real NAV workflow (simplified, anonymized)
  - Gate 1: "Is NAV data complete from all 5 feeds?" (Yes → proceed; No → escalate to data owner)
  - Gate 2: "Does NAV reconcile within 0.1% tolerance?" (Yes → proceed; No → manual review + restatement)
  - Gate 3: "Does NAV pass FCA reporting rules?" (Yes → publish; No → hold, notify Compliance)
- Vocabulary (see Section 4): "Decision Gate" → "NAV Gate" (Schroders term)

---

### Module 2: Foundation — Prompt Engineering (Canonical: Structured Prompts for Enterprise Tasks)

| Field | Value |
|-------|-------|
| **Canonical Course** | Prompt Engineering Levels 1–2 |
| **Client Application** | Automate NAV data enrichment: AI extracts fund prices from feeds, validates against historical NAV |
| **Entry Level** | Level 2 (Foundation) — team familiar with AI concepts; new to prompt design |
| **Learning Outcome** | Write 3 prompts (extract fund price, validate, flag anomalies) that meet Schroders' precision requirements |
| **Time Budget** | 6 hours (2 sessions of 2 hours live + 2 hours homework + 1 hour review) |
| **Assessment** | Practical: "Write a prompt to extract fund price from [data feed]. Test it on 10 historical records. Document edge cases." |
| **Rubric** | Canonical Level 2 rubric + kill criteria (see Section 6) |

**Canonical Content Covered:**
- Prompt anatomy: PERSONA + TASK + CONSTRAINTS + EXAMPLES
- How constraints prevent hallucination (AI making up data)
- Testing prompts against real data

**Schroders-Specific Teaching:**
- Constraint: "NEVER use live market data; only use internal NAV feeds"
- Constraint: "If you're unsure about a price, return NULL, don't guess"
- Constraint: "Log every decision: input → output → confidence score"
- Running example: Real fund price extraction (anonymized: "Fund XYZ, Fund ABC, Fund LMN" instead of real names)

---

### Module 3: Practice — SMCR Audit Trail & Compliance Logging (Canonical: Decision Logging for Regulated Environments)

| Field | Value |
|-------|-------|
| **Canonical Course** | SMCR Audit Trail Design (Depth Level 3 + FS extension) |
| **Client Application** | NAV decision logging: every AI calculation logged (input, output, who reviewed, when, why approved/rejected) |
| **Entry Level** | Level 3 (Practice) — SMCR mandatory for FS clients; can't skip |
| **Learning Outcome** | Design an audit log schema that meets FCA SMCR requirements (who/what/when/why); implement + test with real data |
| **Time Budget** | 8 hours (4 sessions of 1.5 hours live + 4 hours homework + 1 hour review) |
| **Assessment** | Capstone: "Design a NAV decision audit log. Implement for 10 sample calculations. Show that FCA could inspect it and understand every decision." |
| **Rubric** | Canonical Level 3 + Schroders modification (see Section 7) |

**Canonical Content Covered:**
- FCA SMCR rules (who, what, when, why — non-negotiable logging)
- Audit trail design: schema, immutability, retention
- Escalation: how logs trigger manual review

**Schroders-Specific Teaching:**
- Kill criteria: "Do NOT log customer names; use Fund ID + date"
- Kill criteria: "Every AI output must have human reviewer name + timestamp before publication"
- Running example: Real NAV decision workflow + SMCR log for it
- Regulatory context: "This log is what the FCA will ask for if anything goes wrong. Make sure it tells the story clearly."

---

### Module 4: Practice — End-to-End NAV Redesign (Capstone)

| Field | Value |
|-------|-------|
| **Canonical Course** | Full 4-stage pipeline (Ingest → Enrich → Score → Report) |
| **Client Application** | Redesign NAV reporting from scratch: ingest data → validate → apply logic → generate audit trail → publish |
| **Entry Level** | Level 3 (Practice) — capstone, requires modules 1–3 completed |
| **Learning Outcome** | Team produces a working redesign: speeds NAV from 10h to 4h; error rate <0.5%; SMCR log complete |
| **Time Budget** | 10 hours (5 sessions of 2 hours including design, coding, testing, presentation) |
| **Assessment** | Capstone project: Fully documented NAV redesign with:  1) Process diagram (3 gates, 10 decision points), 2) 3 AI prompts (extract, validate, flag), 3) SMCR log schema + 5 sample logs, 4) Time estimate (target <4h), 5) Error reduction analysis |
| **Rubric** | Level 3 scoring (see Section 7) + client success metrics (time, error rate, audit trail completeness) |

**Canonical Content Covered:**
- Ingest: Load data from 5 feeds; validate schema + null rates
- Enrich: Call AI prompts to enrich missing fields; validate against historical NAV
- Score: Apply 3 decision gates (data quality, reconciliation tolerance, FCA compliance)
- Report: Generate audit trail + publish NAV

**Schroders-Specific Teaching:**
- Real data (anonymized): Sample NAV feeds from 5 sources + 10 historical days
- Constraint: "Must complete by 2 PM daily"
- Constraint: "Error rate must be <0.5% to avoid client-facing restatement"
- Constraint: "Every decision logged in SMCR format"
- Success: "By end of week 6, your team can run this process in 4 hours with 1 manual review gate"

---

## 3. Vocabulary Overrides (Canonical ↔ Schroders Language)

Schroders uses specific terminology. Coaches will use these mappings to speak their language from day 1.

| Canonical Term | Schroders Term | Definition | Used In | Example |
|---|---|---|---|---|
| **Decision Gate** | **NAV Gate** | A yes/no rule that determines if process proceeds | Process Design, NAV redesign | "Gate 1: Is data complete?" |
| **Classification Rule** | **Fund Type Selector** | Rule set to bucket funds by regulatory category | NAV validation | "Selector: Equity vs. Fixed Income" |
| **Hallucination** | **Data Invention** | AI makes up data instead of looking it up | Prompt constraints | "Constraint: Do NOT invent NAV if feed missing" |
| **Audit Trail** | **SMCR Log** | Immutable record of who, what, when, why | SMCR module | "SMCR Log: Todd reviewed NAV on May 6 2:30 PM" |
| **Edge Case** | **Exception Scenario** | Rare situation not covered by main logic | Decision gates | "Exception: 1 feed slow — what's our fallback?" |
| **Rollback** | **Manual NAV Override** | Process to correct erroneous AI output | NAV redesign | "If error detected, override and recalculate manually" |
| **Validation** | **Reconciliation** | Checking that outputs match expected values | NAV gates | "Reconciliation gate: NAV vs. previous day within 0.1%" |
| **Escalation** | **Compliance Escalation** | Sending decision to human expert (not automating) | SMCR logging | "If reconciliation fails, escalate to Ops Manager" |

**Coach Usage Rule:** 
- Session 1: Use canonical term + client term (e.g., "We call this a 'Decision Gate,' or in Schroders language, a 'NAV Gate'")
- Session 2+: Use Schroders term primarily; canonical term for clarity only if needed
- Slides: Include vocabulary key on every title slide

---

## 4. Regulatory Overlay (Client-Specific Compliance)

Schroders operates under UK FCA regulation. These constraints override canonical defaults.

| Regulation/Policy | Requirement | Impact on Coaching | Citation |
|---|---|---|---|
| **FCA SMCR 4.2.1** | Every material decision must be logged: who, what, when, why, outcome | SMCR logging mandatory in all modules; audit trail non-negotiable in capstone | FCA SMCR Handbook 4.2.1 |
| **FCA Consumer Duty** | Client communications (incl. NAV) must be fair, clear, not misleading | NAV accuracy gate mandatory; any error must be corrected + restated within 24h | FCA Handbook COBS 2 |
| **GDPR** | Personal data must be protected; anonymized in logs | SMCR logs cannot contain customer names; use Fund ID only | GDPR Articles 5, 32 |
| **Schroders NAV Policy** | NAV must be available by 2 PM for client distributions | Hard deadline; process design must respect this timing | Schroders Policy 2024 (Internal) |
| **Schroders Data Policy** | Do not use live market data in training/demos | Training data must be historical or anonymized; no live feeds | Schroders Risk & Compliance Handbook |
| **FCA Conflicted Transactions Rule** | Fund NAV may not reflect conflicted pricing | Validation gate required: compare NAV to independent valuation service | FCA SMCR 3.4.5 |

**Coach's Role:**
- Before coaching: Confirm client compliance officer reviewed and approved curriculum + examples
- During coaching: If kill criterion triggered (e.g., learner tries to use live data), stop and escalate to V
- Post-coaching: Document all SMCR decisions in Schroders' audit trail + V's copy

---

## 5. Process Examples (Schroders' Real Workflows)

All teaching uses Schroders' actual processes as running examples. Examples are anonymized (fund names, customer names redacted) but structurally real.

### NAV Reporting Workflow (PRIMARY EXAMPLE)

**Current State (10 hours):**

```
Monday 7 AM  ─→  Extract NAV feeds (5 sources: internal fund accounting, 2 custodian systems, pricing service, client data)
Monday 9 AM  ─→  Manual reconciliation: compare feeds, resolve discrepancies
Monday 3 PM  ─→  Risk checks: NAV within ±0.1% of previous day, passes FCA rules
Tuesday 2 PM ─→  Prepare client communication (daily factsheet updates)
Tuesday 4 PM ─→  Manual SMCR log (post-hoc, often incomplete)
Wednesday 4 PM → Publish NAV + send to clients
```

**Teaching Use:**
- **Level 2 Foundation:** "Walk through this workflow step-by-step. Where are the 3 decision gates? What would you automate?"
- **Level 2 Prompt Engineering:** "Design a prompt to extract NAV from Feed #1. How would you prevent hallucination?"
- **Level 3 SMCR:** "For each gate, design the SMCR log entry: who decided? based on what data? timestamp? outcome?"
- **Level 3 Capstone:** "Redesign this entire workflow. Target: ≤4 hours. Show your decision gates + audit trail."

**Anonymized Data Example:**

```
Fund Name (Internal): ABC Technology Fund
Canonical Name: TechFund (in teaching)
NAV from feeds:
  - Internal acctng: £10.457
  - Custodian A: £10.459
  - Pricing service: £10.456
Discrepancy: ±0.03%. Tolerance: ±0.1%. Decision: Proceed. Gate 1 PASS.

Previous day NAV: £10.420
Today NAV: £10.457
Change: +0.35%. Benchmark change: +0.32%. Decision: Within tolerance. Gate 2 PASS.

FCA reporting check: Fund size <£500M, not systemically important. NAV publication not restricted. Gate 3 PASS.

Publish: ✓
SMCR Log: May 6 2:30 PM, Todd reviewed gates 1–3, all passed, NAV published.
```

### Fund Compliance Check (SECONDARY EXAMPLE)

**Current State:** Rules-based, 5 hours/week

**Rules:**
- Equity funds: Must maintain ≥60% equities (if <60%, automatically restrict to Cautious investors)
- Emerging Market funds: Max 30% single-country exposure (if breached, email CIO for override)
- Bond funds: Maturity <5 years (if >5 years, red flag for Compliance review)

**Teaching Use:**
- **Level 2 Foundation:** "This is a decision tree with 5 gates. Walk me through: if an EM fund hits 31% single-country, what's the gate?"
- **Level 2 Prompt Engineering:** "Write a prompt to check fund composition vs. these 3 rules. How would you handle ambiguous classifications?"

**Anonymized Data Example:**

```
Fund: International Value Fund
Equity holdings: 58% (target: ≥60%)
Decision Gate 1: FAIL — equity threshold breached
Action: Restrict to Cautious investors; email CIO for override OR rebalance
SMCR Log: May 6, automated system flagged breach, awaiting CIO decision
```

### Client Commentary Generation (TERTIARY EXAMPLE — Optional Level 3 Deep-Dive)

**Current State:** Templated prose, 2 hours per fund

Example template:
```
"The [Fund Name] delivered [return]% this month, [over/under]performing the [Benchmark] by [bps]. 
This was driven by [sector/geographic] positioning in [Asset Class]. 
Looking ahead, we expect [outlook]."
```

**Teaching Use (Level 3 only):**
- Prompt engineering: "Design a prompt to fill this template with real data. Constraints: must cite 2+ sources, no speculation beyond client guidance, <200 words."
- SMCR logging: "Every commentary piece must be approved by Compliance before publication. Design the audit trail."

---

## 6. Kill Criteria Additions (Hard Stops)

Schroders has hard stops beyond canonical defaults.

| Kill Criterion | Reason | Escalation Path | Example |
|---|---|---|---|
| **Do NOT use live market data** | Training data must be historical or anonymized; live data introduces uncontrollable variables; client liability if data is stale | Stop immediately; escalate to Sarah Chen (COO); V makes final call on override | If learner tries to use real-time pricing feed: STOP. Use demo data instead. Escalate. |
| **Do NOT output NAV without 2-person verification** | FCA Consumer Duty requires fair, accurate NAV; 1-person sign-off is insufficient control | Log to SMCR; escalate to V if override requested | Capstone scenario: "AI calculates NAV. Only 1 person reviews. What's the risk?" ANSWER: Publish without 2-person gate = kill criterion. |
| **Do NOT log customer IDs in audit trails** | GDPR: Personal data in logs = exposure; PII must be pseudonymized | Redact before logging; audit trail must use Fund ID + date, not customer name | If SMCR log reads "Customer: John Smith approved on May 6," that's a kill. Redact: "Fund ABC holder approved May 6." |
| **Do NOT train on post-Apr 2026 regulatory guidance** | Schroders compliance hasn't internally vetted it yet; risk of teaching outdated/incorrect rules | Escalate to Compliance; will be reviewed in Q2 2026 training refresh | New FCA guidance published May 1. Don't teach it until Compliance approves (likely June). |
| **Do NOT override NAV without written approval trail** | Manual overrides must be documented: who, why, approval. No verbal "just fix it" | Require written email + SMCR log before publishing override | Scenario: "System calculated wrong NAV. Ops manager says 'just use the correct value, I'll tell FCA it was a typo.' What do you do?" ANSWER: Get written approval first; log it. |
| **Do NOT publish NAV after 2 PM** | Client distributions depend on 2 PM deadline | Missing deadline = escalate to Todd (Finance Lead) same day; document delay + reason | If process is still running at 1:50 PM with 10 min to go, escalate now. Publish on time or escalate delay. |

**Coach's Protocol:**
- **Pre-session:** Walk team through kill criteria. "If you hit any of these, we stop and escalate per this table."
- **During capstone:** Grade rubric includes kill criteria check: "Rubric score = 0/4 if any kill criterion violated, regardless of other quality."
- **Post-capstone:** If kill criterion triggered, escalate to V immediately (with evidence). V decides if override valid + documents decision.

---

## 7. Assessment Modifications (Schroders-Specific Rubrics)

### Module 1 Rubric: Foundation — Process Design (NAV Gates)

**Canonical Level 2 Rubric (Modified for Schroders):**

| Criterion | Novice (1) | Developing (2) | Proficient (3) | Expert (4) |
|---|---|---|---|---|
| **Process Clarity** | Steps unclear; no sequence | Most steps clear; 1–2 gaps | All steps clear; clear sequence | All steps clear; sequence justified with timing |
| **NAV Gates** | No gates defined | 1–2 gates | 2–3 gates, labeled (e.g., "Data Complete Gate," "Reconciliation Gate") | 3+ gates, labeled, with FCA rule citation + trade-off explanation |
| **Data Sources** | Not identified | Some feeds identified (3–4/5) | All 5 feeds identified; priority order clear | All 5 feeds + fallback sources if 1 fails; tested with real feed outage scenario |
| **Error Handling** | No escalation path | Ad-hoc escalation ("call someone") | Escalation path: if [condition], escalate to [person] | Escalation path + timing SLA (e.g., "If reconciliation >0.1%, escalate to Ops within 15 min") |
| **Deadline** | No timeline | Timeline mentioned but vague | Process flow shows <4 hour timeline | Process timed: Gate 1 ≤30 min, Gate 2 ≤60 min, Gate 3 ≤30 min, publish by 2 PM |
| **Documentation** | Undocumented | Notes only | Process documented with process diagram | Process documented + includes SMCR audit trail at each step |

**Score to Pass:** ≥3/4 to advance to Module 2

**Kill Criteria Check:** If learner's process allows > 4 hours OR violates any kill criterion, score = 0/4 regardless of other quality

---

### Module 2 Rubric: Foundation — Prompt Engineering (NAV Data Extraction)

| Criterion | Novice (1) | Developing (2) | Proficient (3) | Expert (4) |
|---|---|---|---|---|
| **Prompt Structure** | Missing core components (PERSONA, TASK, CONSTRAINTS) | Has 3/4 components; some unclear | All 4 components present; clear + testable | All 4 components + reasoning for each constraint |
| **Constraints** | Weak or absent ("be accurate") | Generic ("extract data") | Specific Schroders constraints (e.g., "Return NULL if unsure; never guess") | Specific + hierarchical (e.g., "If source A fails, try B; if B fails, alert Ops") |
| **Testing** | Prompt not tested | Tested on 1–2 examples | Tested on 5–10 examples; edge cases identified | Tested on 10 examples + 2 edge cases; pass/fail rates documented |
| **Logging** | No logging specified | Generic logging | Logs key fields (input, output, confidence) | Logs SMCR-ready (who asked, what was extracted, when, confidence, who verified) |
| **Hallucination Prevention** | No mention | Generic ("don't make things up") | Explicit NULL/escalation paths if data missing | Tested for hallucination: ran prompt on incomplete data; verified it escalates, doesn't invent |

**Score to Pass:** ≥3/4 to proceed to capstone

**Kill Criteria Check:** If prompt allows live market data OR doesn't include NULL/escalation logic = 0/4

---

### Module 3 Rubric: Practice — SMCR Audit Trail (NAV Decision Logging)

| Criterion | Novice (1) | Developing (2) | Proficient (3) | Expert (4) |
|---|---|---|---|---|
| **Log Schema** | No schema | Schema exists but incomplete (missing who, what, when, why) | Complete: who/what/when/why/outcome; all fields required | Complete schema + fields linked to FCA rule citations |
| **PII Handling** | Log contains customer names | Log uses some pseudonyms but inconsistent | All personal data pseudonymized; Fund ID + date only | Pseudonym + lookup table design documented; GDPR-compliant |
| **Verification Gate** | No verification requirement | Verification mentioned; not documented | 2-person verification required; logged (reviewer 1 name, reviewer 2 name, timestamp) | 2-person gate + audit trail showing approval chain + escalation if reviewers disagree |
| **Testing** | Schema designed but not tested | Tested on 2–3 decisions | Tested on 5–10 sample NAV decisions; logs are readable + defensible | Tested on 10 decisions + presented to Compliance: "Could you defend this if FCA asks?" |
| **Completeness** | <50% of decisions logged | 50–75% logged | 75–90% logged | 95%+ logged; all material decisions documented |
| **Escalation Trail** | No escalation logged | Escalations mentioned informally | Escalations logged: condition + who it went to + decision | Escalations logged with full chain: initial gate → escalation reason → reviewer → decision → outcome |

**Score to Pass:** ≥3/4 to qualify for capstone

**Kill Criteria Check:** If log contains PII OR verification is 1-person only = 0/4

---

### Module 4 Rubric: Practice — Capstone (Full NAV Redesign)

This is the summative assessment. Must score ≥3/4 in all three criteria below.

| Criterion | Novice (1) | Developing (2) | Proficient (3) | Expert (4) |
|---|---|---|---|---|
| **Process Design (Process Diagram)** | Unclear; <2 gates | 2–3 gates; some unclear | 3+ gates labeled; decision logic clear | 3 gates + timing for each; trade-offs articulated (speed vs. accuracy) |
| **Prompt Quality (3 Prompts: Extract, Validate, Flag)** | <2 prompts present; weak constraints | 3 prompts present; generic constraints | 3 prompts, Schroders-specific constraints, tested on 5+ examples | 3 prompts + edge case documentation; hallucination prevention demonstrated |
| **SMCR Compliance (5 Sample Logs)** | <2 sample logs; missing fields | 3–4 logs; fields present but incomplete | 5 logs, all fields complete; PII-safe; 2-person verification shown | 5 logs + audit chain shown; ready for FCA inspection |
| **Timeline Achievement (Target <4 hours)** | Process >6 hours | Process 4–6 hours | Process ≤4 hours; timing validated with actual data | Process ≤4 hours; timing breakdown per gate + total buffer documented |
| **Error Reduction Analysis** | No error analysis | Error rate mentioned but not quantified | Error rate estimated <1% (improved from 2%) | Error rate validated <0.5% on test data; comparison with old process documented |
| **Implementation Readiness** | Conceptual only | Partial implementation; missing pieces | Ready to hand to dev team; all decisions + logic clear | Ready to hand to dev team + includes testing plan + SMCR audit protocol |

**Final Score Calculation:**
- **Pass:** All 6 criteria scored ≥3/4 = team advances (eligible for Level 4 or graduation)
- **Conditional Pass:** 5 criteria ≥3/4, 1 criterion = 2/4 = can resubmit that criterion within 1 week
- **Fail:** Any criterion <2/4 OR any kill criterion violated = resubmit full capstone after remedial 1:1 coaching

**Kill Criteria Check:** 
- If process allows NAV publication after 2 PM = 0/4 (automatic fail)
- If SMCR logs contain customer PII = 0/4 (automatic fail)
- If verification gate is 1-person = 0/4 (automatic fail)

---

## 8. Delivery Format & Session Plan

### Cohort & Team

- **Cohort Size:** 8 Schroders team members (mix of Finance, Ops, Compliance)
- **Lead Coach:** V (or named deputy)
- **Subject Matter Expert (Client-side):** Todd Smith, Finance Lead (validates NAV workflow accuracy + business constraints)
- **Compliance Reviewer:** Sarah Chen, COO (approves curriculum + escalations; signs off SMCR design)
- **Format:** Hybrid (2 in-person workshops + 4 online sessions)
- **Location:** Schroders London office (90 Bishopsgate) + Zoom for remote

### 6-Week Schedule

| Week | Module | Session | Format | Date/Time | Duration | Cohort | Topic |
|---|---|---|---|---|---|---|---|
| **Week 1** | Foundation 1 | 1.1 | In-person + lunch | Tue May 7, 10:00–11:30 | 1.5h | All 8 | "Why NAV Redesign? Current Workflow Anatomy" — Walk through today's 10h process; identify pain points; preview gates |
| | | 1.2 | Online | Thu May 9, 10:00–11:30 | 1.5h | All 8 | "Decision Gate Design" — Design 3 gates for NAV; map to FCA rules; assign escalation paths |
| | | HW | Async | Fri May 10 | 1h | All 8 | Homework: Refine gate logic; add 5 edge cases |
| **Week 2** | Foundation 2 | 2.1 | Online | Tue May 14, 10:00–12:00 | 2h | All 8 | "Prompt Engineering Basics" — Anatomy of working prompt; examples (extract fund price, validate, flag); why constraints matter |
| | | 2.2 | Online | Thu May 16, 10:00–12:00 | 2h | All 8 | "Write + Test Prompts" — Cohort writes extraction prompt; test on 10 NAV scenarios; review + feedback |
| | | HW | Async | Fri May 17 | 2h | All 8 | Homework: Refine prompts; test edge cases (incomplete feeds, stale prices) |
| **Week 3** | Foundation 2 | 2.3 | In-person + review | Tue May 21, 14:00–15:30 | 1.5h | All 8 | "Applied Task Review" — Cohort presents their NAV redesign sketches (gates + prompts); expert review from Todd |
| | | | | | | | **Assessment Gate:** Must score ≥3/4 on Module 1 + 2 rubrics to proceed |
| **Week 4** | Practice 1 | 3.1 | Online | Tue May 28, 10:00–11:30 | 1.5h | All 8 | "SMCR Audit Trail Design" — FCA rules; audit schema; who/what/when/why/outcome; 2-person verification gates |
| | | 3.2 | Online | Wed May 29, 10:00–11:30 | 1.5h | All 8 | "Build Audit Logs" — Cohort designs SMCR schema; creates 3 sample logs for NAV decisions; Compliance review |
| | | 3.3 | Online | Thu May 30, 14:00–15:30 | 1.5h | All 8 | "Audit Trail Testing" — Simulate FCA inspection: "Here are 5 NAV decisions. Explain them from the audit trail." |
| | | HW | Async | Fri May 31 | 2h | All 8 | Homework: Finalize SMCR schema; test on 10 sample decisions |
| **Week 5** | Practice 2 | 4.1–4.3 | In-person (2 days) | Tue–Wed Jun 4–5, 9:00–17:00 | 12h (6 days) | 4 learners (A) + 4 (B) split | **CAPSTONE:** Full NAV Redesign Project |
| | | | | | | | **Cohort A (Tue–Wed):** Design + implement NAV workflow redesign; write decision gates + prompts + SMCR logs |
| | | | | | | | **Cohort B (Thu–Fri):** Same capstone on parallel schedule |
| **Week 6** | | 4.4 | In-person (presentations) | Fri Jun 6, 10:00–12:00 | 2h | All 8 | **CAPSTONE PRESENTATIONS:** Each cohort presents redesign (process, prompts, audit trail, timeline, error reduction) to Todd + Sarah |
| | | | | | | | **Assessment Gate:** Must score ≥3/4 on capstone rubric to pass + graduate |
| | | Debrief | Online | Fri Jun 6, 14:00–15:00 | 1h | All 8 | "What's Next?" — Review success metrics; plan rollout; training for wider team |

**Session Format Details:**

- **In-Person (Tue & Wed):** 90 Bishopsgate, Schroders, 9am–5pm with lunch 1–2pm. Includes live coding/design, group debate, Q&A with Todd + Sarah
- **Online (Zoom):** 1:30 pm GMT / 10:00 am EDT. Slides shared; breakout rooms for group work; recordings available for async review
- **Async Homework:** Recorded video feedback (Loom) + written rubric comments; 24-hour turnaround

**Prerequisite for Capstone:**
- All 8 must pass Module 1 + 2 assessments (≥3/4 on Foundation rubrics)
- If anyone scores <3/4, 1:1 remedial coaching week of May 20–24, then re-assess before capstone
- Anyone who passes all gates is eligible to help teach follow-on cohort (Level 4 pathway)

---

## 9. Success Metrics (Observable Outcomes)

All metrics are Schroders-owned, measurable, tracked post-engagement.

### Quantitative Metrics

| Metric | Baseline | Target | Timeline | Owner | Measurement Method | Success Threshold |
|---|---|---|---|---|---|---|
| **NAV Report Time** | 10 hours/week | ≤4 hours/week | End of Week 6 (live test) | Todd | Time tracking (Jira/Outlook calendar) for 2 weeks post-engagement | ≥60% reduction = success |
| **NAV Error Rate** | 2% | <0.5% | End of Week 6 + 2-week live test | Risk team | Spot check 20 NAV decisions: compare to manual audit | Error rate ≤0.5% = success |
| **SMCR Audit Trail Completeness** | 40% (post-hoc, incomplete) | 100% | End of Week 6 + 2-week live test | Compliance | Audit trail audit: sample 10 decisions; all fields present? | 100% complete = success |
| **Team Readiness (Pass Rate)** | 0 trained | 8 Proficient + 1 Expert | End of Week 6 | V/Coach | Capstone rubric scoring | 8 ≥3/4 + 1 ≥4/4 = success |
| **Cost Avoidance** | £180k/year (3 FTEs × 50% on NAV) | £120k/year (2 FTEs × 50%) | Year 1 post-engagement | Finance | Headcount + time tracking | £60k/year saved = ROI 3.2x on £18.5k engagement |

### Qualitative Metrics

| Metric | Target | Timeline | Method | Success Threshold |
|---|---|---|---|---|
| **Team Satisfaction** | ≥80% would recommend | Week 6 debrief | NPS survey (1 question: "Would you recommend this coaching to other teams?") | ≥7/10 average |
| **Compliance Confidence** | Sarah (COO) signs off: "Design is FCA-defensible" | Week 6 capstone review | Compliance sign-off on capstone SMCR design | Written approval from Sarah |
| **Business Impact** | Todd: "This is production-ready" | Week 6 + 2-week live test | Go-live approval; rollout plan documented | Signed rollout plan from Todd |
| **Next Steps** | 50% of team moves to Level 4 mentoring OR wider firm training | Post-engagement | Follow-on engagement conversation | 1–2 team members enroll in Level 4 |

### Post-Engagement Reporting (30 Days)

- **Week 7 (post-end):** Schroders runs redesigned NAV process live; coach observes + collects metrics (time, error rate, audit completeness)
- **Week 8:** Coach sends report to Todd + Sarah: metrics vs. targets + ROI analysis + lessons learned
- **Week 9:** Optional 1:1 debrief with V if satisfaction <80% OR if any kills criteria were hit during pilot

---

## 10. Pre-Engagement Checklist (Coach Prep)

Before Todd and team arrive May 7:

- [ ] **Read this adapter** (30 min)
- [ ] **Read Canonical Doctrine** (45 min) + DEPTH_MODEL (45 min)
- [ ] **Prepare Schroders-specific slides** (2 hours): Replace generic examples with NAV workflow examples (using anonymized data above)
- [ ] **Vocabulary reminder card** (print Section 3): Coach keeps this visible during all sessions
- [ ] **Meet Todd Smith** (1:1, 30 min before Week 1): Confirm vocabulary, processes, kill criteria, timeline
- [ ] **Confirm data availability** (30 min): Validate that anonymized NAV data examples are accessible + realistic
- [ ] **Compliance pre-approval** (1 email to Sarah): Send curriculum outline + kill criteria; get written OK before Week 1
- [ ] **Test Zoom + breakout rooms** (30 min): Tech check for online sessions
- [ ] **Print rubrics** (Section 7): Have paper copies for Week 3 + Week 6 reviews
- [ ] **Prepare capstone project brief** (1 hour): Write capstone instructions + scoring rubric for handout at start of Week 5

---

## 11. Coach's Instructions (Delivery)

### Before Each Session

1. **Review that day's vocabulary** (Section 3) — speak like Schroders from moment 1
2. **Check kill criteria** — if today's exercises could trigger one, flag it upfront
3. **Have Todd's contact** ready — if escalation needed, know who to call immediately

### During Sessions

1. **Use running examples from Section 5** — every principle illustrated with NAV workflow or Fund Compliance process
2. **Name the gates by Schroders term** — "NAV Gate" not "Decision Gate" after Week 1 intro
3. **Record attendance + feedback** — who was engaged? who struggled? use for remedial 1:1s
4. **Pause for calibration** — "Does this match your actual NAV process?" (weekly check-in with Todd)

### After Each Module

1. **Score assignments immediately** — turn rubrics around within 24 hours
2. **Provide video feedback** (Loom) — "Here's what you nailed, here's what to fix"
3. **Update delivery_plan** — actual time vs. planned? Any team members falling behind?
4. **Log SMCR decisions** — "Cohort trained on deterministic process design, [date] [time], intent: improve NAV speed and compliance control. Trainer: [name]"

### Capstone Week

1. **Assign capstone brief** at start of Week 5 — clear written instructions + rubric
2. **Set 24-hour feedback rule** — capstone submitted Friday → feedback by Monday
3. **Schedule presentations** Friday Week 6 — live, in-person if possible; Todd + Sarah attend
4. **Prepare sign-off meeting** with Todd — "Are we go-live? What's the next phase?"

### Post-Engagement (30 Days)

1. **Observe live pilot** (Week 7) — sit with Ops team as they run new NAV process; time it, capture errors
2. **Write metrics report** (Week 8) — report success metrics vs. targets
3. **Debrief with V** if needed (Week 9) — flag any issues, escalations, follow-on opportunities

---

## 12. Client's Instructions (Schroders)

### What YOU Customize (Owner: Schroders)

You own these files; update as needed:

1. **vocabulary.md** — If we missed Schroders jargon, add it
2. **processes.md** — As NAV process evolves, add new workflows or edge cases
3. **kill_criteria.md** — New FCA rule? New firm policy? Add it here
4. **delivery_plan.md** — Track actual attendance, reschedule if needed, update timelines
5. **regulatory.md** — FCA guidance changes? Compliance updates this quarterly

### What YOU DON'T Change

- Canonical content (CANONICAL_DOCTRINE.md, DEPTH_MODEL.md, ADAPTER_TEMPLATE.md)
- Coach-delivered lessons (coach owns slide deck, live delivery, facilitation)
- Core rubric structure (only content in Section 7 may be adapted)

### When to Escalate to V

- **Kill criterion violated** (e.g., learner uses live market data) → Todd escalates to V; V decides if override
- **Regulatory dispute** (e.g., "Is this SMCR-compliant?") → Compliance escalates to V + Client Compliance Officer
- **Team falling behind** (e.g., <3/4 pass rate) → Coach escalates; V provides remedial 1:1 coaching week of May 20–24
- **Post-engagement issues** (e.g., NAV timeline still 6+ hours) → Todd + V 1:1 debrief; may warrant follow-on engagement
- **Satisfaction <70%** → V investigates; may refund portion of fee or provide free follow-up coaching

### Success Ownership

Your team owns these commitments:

| Owner | Commitment | By When |
|---|---|---|
| **Todd (Finance)** | Attend all 6 weeks; attend capstone presentations | Jun 6 |
| **Sarah (COO)** | Approve curriculum; attend Week 3 + Week 6 reviews; sign-off on SMCR design | Jun 6 |
| **Compliance** | Review kill criteria; sign off on SMCR schema; audit 5 sample logs | May 31 |
| **All 8 team members** | Attend sessions; complete homework; pass assessments (≥3/4); participate in capstone | Jun 6 |
| **Todd (Go-Live Owner)** | Run live pilot (Week 7); measure metrics; report results (Week 8); approve rollout | Jun 20 |

---

## Change Log (Adapter Updates)

| Date | Author | Change | Reason | Evidence | Status |
|---|---|---|---|---|---|
| 2026-04-17 | V | Created adapter_schroders_example.md | Initial demo for Todd pitch (Finance Lead) | Client intake meeting 2026-04-10 | promoted (ready for demo) |

---

## Summary: What This Adapter Delivers to Schroders

✓ **Customized curriculum** — 4 modules, 22 hours, tailored to NAV reporting pain point  
✓ **Client-specific examples** — Every lesson uses Schroders' real processes (anonymized)  
✓ **Regulatory alignment** — SMCR audit trail built into every module; FCA compliance checked at gates  
✓ **Business outcome** — NAV time ≤4 hours (60% reduction); error rate <0.5%; 8 trained team members  
✓ **Scalable model** — Once capstone passes, top 1–2 performers can teach wider firm (Level 4 pathway)  
✓ **Production-ready** — By end of Week 6, Schroders can run live NAV redesign; audit trail FCA-defensible  

---

## Files Included in Schroders Adapter Package

- [x] **adapter_schroders_example.md** (this file — the manifest)
- [ ] vocabulary.md (Schroders language mappings — draft provided; client refines)
- [ ] processes.md (NAV workflow + Fund Compliance examples — draft provided; client refines)
- [ ] regulatory.md (FCA + Schroders policy constraints — pre-populated; client updates quarterly)
- [ ] assessment_modifications.md (Schroders-specific rubrics — draft provided)
- [ ] kill_criteria.md (Hard stops — pre-populated; client adds new policies)
- [ ] delivery_plan.md (6-week schedule, session details, team roles — pre-populated)
- [ ] README.md (Quick-start for Schroders: "How to use this adapter" — coach provides)

---

**DEMO STATUS:** This adapter is production-ready in structure and content. All examples are grounded in asset management domain practice but anonymized for demo safety. Ready for V's pitch to Todd Smith, Finance Lead, Schroders plc.

**CONFIDENTIALITY:** This is a DEMO. No real Schroders data, client names, or confidential process details are included. Safe for portfolio, pitch, case study use.
