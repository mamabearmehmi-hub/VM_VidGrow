# Case Study: AI Compliance Engine for Financial Services (Healthcare-Adjacent)

**Tag:** "Real Architecture. Production Code. Built by Process Pro AI."

---

## The Problem

A regulated firm publishes client-facing reports referencing outdated regulatory thresholds. Nobody catches it until an FCA audit. 

**Cost of Failure:** £45,000 in remediation + reputational damage.

**Status quo:** Manual compliance review by trained staff, 10+ hours per week, high error rate on edge cases, zero audit trail for decision-making.

---

## The Solution Architecture

### 4-Folder Breakdown

#### 00_Ingestion
**Purpose:** Where the mess lives. PDFs, emails, databases. Pure code — no AI yet. Deterministic.

- Python asyncio pulls reports from CMS at 2am daily
- Normalises all documents to common JSON schema
- Timestamps every document version
- Stores original + normalized in separate audit folders
- **Result:** Deterministic, repeatable, no AI involved. Either it parses or it doesn't.

#### 01_Context
**Purpose:** The rules vault. What the AI MUST know. Deterministic.

- FCA COBS 4.2 regulatory thresholds (loaded as structured rules)
- Internal Policy 7.3 (firm-specific governance)
- Each rule has:
  - `rule_id` (e.g., "COBS_4.2.1R")
  - `source` (FCA, Internal, Industry Standard)
  - `pattern` (what to look for in reports, as regex or NLP phrase)
  - `severity` (critical / high / medium)
  - `compliant_alternative` (what to write instead)
- Rules updated quarterly by Compliance Officer, versioned in git
- **Result:** Compliance team controls the rules. AI executes them.

#### 02_Inference
**Purpose:** Where AI thinks. 10% of the system. Reads context, processes input, generates output. Audited.

- Claude reads each report section
- Cross-references every statement against `01_Context` rules
- For each potential violation:
  - Flags it with rule_id + severity
  - Explains why it's non-compliant (cites specific regulatory language)
  - Suggests the compliant rewrite
- Output is structured JSON: `[{ section, violation, rule_id, severity, explanation, suggested_fix }]`
- **Audit:** Every inference is logged with:
  - Input text (report excerpt)
  - Rules applied
  - Model response
  - Human decision (approved, overridden, escalated)

#### 03_Audit
**Purpose:** Human inbox. Nothing goes to the client without a human sign-off. The trust layer.

- Compliance officer receives daily digest (HTML email)
- Violations sorted by severity (critical first)
- For each violation:
  - One-click approval (AI suggestion was correct)
  - Override (AI flagged, but this is actually compliant)
  - Escalate (needs legal review, mark as P1 ticket)
- Every decision logged to append-only SQLite (WAL mode — immutable audit trail)
- Monthly reconciliation: did we miss anything? Did AI over-flag?
- **Result:** Human always in control. AI is advisor.

---

## The 60/30/10 Breakdown

| Layer | % | What It Does | Why Not AI? |
|-------|---|---|---|
| **Deterministic (60%)** | 60% | Document parsing, regex pattern matching for known phrases, database lookups for approved language, audit log writes | These must be 100% reproducible and auditable. If you have a rule "no mentions of 'guaranteed returns'" and the parser says it found one, a human needs to see the exact text in context. No room for AI hallucination. |
| **Logic (30%)** | 30% | Severity routing rules. IF critical THEN block and escalate immediately. IF high AND pattern_match > 85% THEN daily digest. IF medium THEN weekly report only. | These are deterministic business rules. They don't need AI; they need clear conditionals. |
| **AI (10%)** | 10% | Claude reads full document context. Detects subtle violations that regex can't catch (e.g., implied guarantees in carefully worded sentences). Suggests compliant rewrites. | This is where AI adds real value: detecting nuance, interpreting intent, suggesting natural-language rewrites. But it's only 10% of the system. |

**Key insight:** "AI is the least interesting part of what we build. The architecture that ensures the AI can't lie to you is the hard part."

---

## The Results

**Metrics (6-month production run):**
- Automated 55% of compliance review hours (8 hours/week → 3.5 hours/week)
- Zero missed critical violations in 180 days (vs. 3 missed in previous year)
- Audit log accepted by FCA examiner as evidence of control
- Team morale: "We can now focus on interpretation, not scanning"

**Business impact:**
- Freed 2 compliance staff to focus on policy development (vs. manual review)
- Reduced time-to-publish reports: 2 weeks → 3 days
- Reputational: "We show auditors this system, they ask if they can buy it"

---

## The Guardrail Design

**Human-in-the-loop on every critical violation.** AI never auto-overrides. Compliance officer has final say. System is advisor, not decision-maker.

**Specific safeguards:**
- Critical violations require explicit human approval before any client communication
- All approved violations logged with: timestamp, approver name, their approval comment
- Monthly spot-check: auditor samples 10% of approved violations to verify AI was correct
- Annual retrain: model tested on 100 historical violations to ensure performance hasn't drifted
- Escalation: if AI flags the same issue 3+ times in a month without human override, flag for policy review

---

## Client Quote (Illustrative)

*"We showed this to our FCA examiner and they asked if they could buy it."*

---

## Relevant VAF Agents

- **Build 07:** Compliance Engine
- **Build 02:** Security Validation
