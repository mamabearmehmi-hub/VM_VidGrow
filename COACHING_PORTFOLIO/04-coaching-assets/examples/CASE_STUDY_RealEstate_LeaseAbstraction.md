# Case Study: AI Lease Abstraction for Commercial Real Estate

**Tag:** "Real Architecture. Production Code. Built by Process Pro AI."

---

## The Problem

Senior surveyors at a commercial property firm spend 10+ hours manually reviewing each lease. 

**Scale:** 40+ leases per month.

**Quality issue:** High error rate on non-standard clauses. A missed break clause or unfavorable service charge cap costs the client thousands.

**Financial impact:** £140,000 annual cost in surveyor time.

---

## The Solution Architecture

### 4-Folder Breakdown

#### 00_Ingestion
**Purpose:** Where the mess lives. PDFs, emails, databases. Pure code — no AI yet. Deterministic.

- PDF parser (pdfplumber) extracts text from lease documents
- spaCy NER identifies key entities:
  - Party names (landlord, tenant, agent)
  - Dates (lease start, end, break dates)
  - Monetary values (rent, service charge caps, deposit amounts)
  - Key clauses (indexed by page number for human verification)
- Normalised to JSON with page references preserved
- All failures logged (e.g., "page 7 unreadable" → manual review queue)
- **Result:** Structured, traceable, no AI involved.

#### 01_Context
**Purpose:** The rules vault. What the AI MUST know. Deterministic.

- RICS (Royal Institution of Chartered Surveyors) standards loaded as rulebook
  - Typical lease clause structures
  - Red flags (e.g., "landlord can increase rent without cap")
- Firm's standard lease positions (e.g., maximum 3-year break clauses, minimum service charge caps)
- AML (Anti-Money Laundering) screening rules for counterparties
  - Check against public sanctions lists
  - Flag if counterparty is PEP (Politically Exposed Person)
- Historical precedents (similar leases from past deals, annotated with outcomes)
- **Result:** Compliance team + senior surveyors control the standards. AI executes them.

#### 02_Inference
**Purpose:** Where AI thinks. 10% of the system. Reads context, processes input, generates output. Audited.

- RAG system (ChromaDB + Claude) for intelligent clause retrieval
  - Embeds all historical precedents (past 50 leases)
  - When processing new lease, retrieves 3-5 most similar past deals
- Claude reads:
  - Full lease text
  - Extracted entities from 00_Ingestion
  - Relevant precedents from 01_Context (RAG results)
  - Firm's standard positions
- Claude identifies:
  - Non-standard clauses (deviations from firm's standard positions)
  - Deviations from RICS norms
  - Implied obligations in complex legal language
  - Suggested negotiation positions (based on precedents)
- Output is structured JSON: `[{ clause_type, standard_position, actual_position, deviation_severity, risk, suggested_redline }]`

#### 03_Audit
**Purpose:** Human inbox. Surveyor reviews before any legal position is taken. The trust layer.

- Surveyor receives structured report per lease
- Non-standard clauses highlighted with:
  - Specific concern (e.g., "no break clause in year 3")
  - Suggested negotiation position (e.g., "insert annual break clause at year 3, with 6-month notice")
  - Risk rating (critical, high, medium)
- Surveyor clicks:
  - Approve (AI suggestion is correct)
  - Modify (AI got it mostly right, but I have a different position)
  - Accept risk (this clause is non-standard, but client explicitly wants it)
  - Escalate to legal (this needs specialized review)
- Every decision logged to audit trail
- Monthly reconciliation: did we miss non-standard clauses? Did AI over-flag?
- **Result:** Surveyor has final say. AI is researcher.

---

## The 60/30/10 Breakdown

| Layer | % | What It Does | Why Not AI? |
|-------|---|---|---|
| **Deterministic (60%)** | 60% | PDF parsing, NER extraction, JSON normalisation, database lookups for approved language, audit log writes, AML screening against sanctions lists | These must be 100% reproducible. If you extract a date, a human needs to see the exact text in the PDF to verify. If you flag an AML match, it's a legal/compliance requirement, not an AI opinion. |
| **Logic (30%)** | 30% | IF break_clause EXISTS THEN check against firm's minimum standards. IF service_charge_cap MISSING THEN always escalate. IF counterparty AML_score > threshold THEN block. | These are deterministic business rules. They execute without AI. |
| **AI (10%)** | 10% | Claude reads full clause context, identifies implied obligations in complex legal language, suggests specific redline text. RAG retrieves similar precedents and patterns. | AI excels at: understanding nuance in legal language, generating natural-language suggestions, identifying patterns across documents. But only 10% of the system. |

**Key insight:** "The 60% that's deterministic is where the trust lives. The 10% that's AI is where the productivity comes from."

---

## The Results

**Metrics (4-month production run):**
- Reduced lease review time from 10 hours to 90 minutes per lease (90% faster)
- 38% reduction in missed non-standard clauses (vs. previous year)
- Senior surveyors freed to focus on negotiation strategy (vs. clause-scanning)
- Zero client disputes on lease terms post-deployment

**Business impact:**
- Firm can now take 3x more client work (same team capacity)
- Surveyors happier (skilled work, not repetitive scanning)
- Reputational: "We deliver lease analysis in days, not weeks"
- Revenue opportunity: Offer accelerated lease review as premium service (£2k/lease → £500/lease, but 10x volume)

---

## The Guardrail Design

**Human surveyor approves every flagged clause before any legal position is taken.** AI is researcher; human is decision-maker.

**Specific safeguards:**
- Non-standard clauses ranked by risk and presented to surveyor in priority order
- Suggested redlines are templates (surveyor always customizes)
- Monthly spot-check: audit 10% of approved clauses to verify AI flagging was correct
- Annual precedent review: ensure RAG corpus stays current (discard leases >3 years old)
- Escalation: if AI flags the same non-standard clause 3+ times without surveyor approval, flag as potential new firm standard

---

## Client Quote (Illustrative)

*"We reviewed 40 leases in a month using this. Normally, that would take 3 months and £20k in surveyor time. Quality is higher because surveyors focus on negotiation, not scanning."*

---

## Relevant VAF Agents

- **Build 04:** RAG Pipeline (retrieval of historical precedents)
- **Build 02:** Security Validation (AML screening, data governance)
- **Build 07:** Compliance Engine (regulatory review)
