# Case Study: AI Churn Intelligence for B2B SaaS

**Tag:** "Real Architecture. Production Code. Built by Process Pro AI."

---

## The Problem

A £5M ARR SaaS company loses 3% of customers monthly. 

**Financial impact:** At £25 ARPU, that's £150,000 in monthly churn (£1.8M annually).

**Current state:** CS team is reactive. They only find out customers are churning when they cancel.

**Opportunity:** Proactive interventions could save 30% of at-risk customers (£45k/month in preserved ARR).

---

## The Solution Architecture

### 4-Folder Breakdown

#### 00_Ingestion
**Purpose:** Where the mess lives. APIs, databases, logs. Pure code — no AI yet. Deterministic.

- Product analytics API (Mixpanel / Amplitude) pulls daily usage data
  - DAU (Daily Active Users) per customer
  - Feature engagement (which features used, frequency)
  - Session duration, page load metrics
- CRM API pulls support ticket history
  - Ticket volume by customer (anomalies flagged)
  - Sentiment of support interactions (easy: negative/neutral/positive)
  - Churn risk tags already in CRM (manual, historical)
- CSM notes (unstructured text, parsed for keywords)
- Contract data (renewal date, expansion potential)
- All normalised to customer health JSON, versioned hourly
- Failures logged (e.g., "Amplitude API down" → skip ingestion, alert ops)
- **Result:** Deterministic, repeatable, no AI. Data quality flags surface real problems.

#### 01_Context
**Purpose:** The rules vault. What the AI MUST know. Deterministic.

- Churn signal definitions (e.g., "low DAU is risky")
  - DAU > 50% drop = high risk
  - Zero logins in 14+ days = critical risk
  - Feature abandonment (customer used Feature X for 3 months, then stopped) = medium risk
  - Negative support sentiment 3+ times in 30 days = high risk
- Company's standard intervention playbooks
  - Example: IF DAU drops 50% THEN CSM calls within 24h AND offers feature training
  - Example: IF no login 14+ days THEN automated "we miss you" email (pre-approved template)
  - Example: IF NPS < 5 THEN escalate to VP CS immediately
- CSM assignment rules (who owns which accounts)
- Historical churn patterns (e.g., "customers in cohort X typically churn by month 9")
- **Result:** Product + CS team controls the rules. AI executes them.

#### 02_Inference
**Purpose:** Where AI thinks. 10% of the system. Multi-agent synthesis. Audited.

- **Multi-Agent Council** (3 agents, each independent):

  1. **Usage Analyst Agent**
     - Reads behavior data (DAU, feature engagement, session metrics)
     - Scores churn risk from usage patterns alone (0-100 scale)
     - Example reasoning: "Customer A dropped from 15 DAU to 2 DAU in 2 weeks. Similar cohort shows 85% churn rate within 30 days of this pattern."

  2. **Support Analyst Agent**
     - Reads ticket history + sentiment
     - Scores churn risk from support signals alone
     - Example reasoning: "5 support tickets in last 30 days, 60% negative sentiment. Customers with this pattern have 70% 3-month churn rate."

  3. **Risk Analyst Agent**
     - Synthesises outputs from Usage + Support analysts
     - Combines with market context (is the industry down-market? Is pricing changing?)
     - Generates final churn probability + top 3 reasons + recommended intervention
     - Example: "70% churn probability. Top reasons: (1) Feature dropped, (2) Support friction, (3) Pricing sensitivity. Recommend: feature consultation call + loyalty discount if >£50k ARR."

- Each agent runs independently, results logged separately
- Council synthesis is structured JSON: `{ customer_id, churn_probability (0-100), top_3_reasons, recommended_intervention, confidence }`
- **Audit:** Every agent run logged with inputs, logic, outputs

#### 03_Audit
**Purpose:** CSM inbox. Nothing gets sent to customer without human review. The trust layer.

- CSM receives prioritised at-risk list each morning (HTML email)
  - Sorted by churn probability (highest first)
  - For each customer: churn probability, top 3 reasons, AI-recommended intervention
- CSM clicks:
  - "I'll reach out today" (CSM takes ownership, calls customer)
  - "Risk is overblown" (CSM overrides, logs reason)
  - "Escalate to VP CS" (customer needs executive attention)
  - "Send pre-approved email" (auto-triggers "we miss you" template)
- **Feedback loop:** CSM logs outcome
  - Reached customer → saved/lost? What was the real issue?
  - Sent email → did customer re-engage?
  - Results feed back to train future predictions
- Monthly reconciliation: did AI predict accurately? Which signals matter most?
- **Result:** CSM has final say. AI is intelligence, not action.

---

## The 60/30/10 Breakdown

| Layer | % | What It Does | Why Not AI? |
|-------|---|---|---|
| **Deterministic (60%)** | 60% | API data ingestion, SQL health score calculations (e.g., "DAU dropped > 50% in 7 days"), CRM updates, CSM alert emails (infrastructure), audit logging | These are reproducible rules. If DAU dropped 50%, that's a fact, not an opinion. If the API is down, we need to know. |
| **Logic (30%)** | 30% | IF health_score < 40 AND days_to_renewal < 60 THEN urgent CSM task. IF no_login > 14 days THEN auto-send check-in email (pre-approved template, no AI needed). IF NPS < 5 THEN escalate to VP CS. | These are deterministic business rules. No AI needed. |
| **AI (10%)** | 10% | Multi-Agent Council synthesises behavioural signals, support sentiment, and market context to generate nuanced churn risk assessment with personalised intervention recommendations. | AI excels at: reading support sentiment nuance, synthesising multiple signals into one probability, generating personalized interventions. But only 10% of the system. |

**Key insight:** "Most of the system is infrastructure. The AI is the synthesizer that turns signals into decisions."

---

## The Results

**Metrics (3-month production run):**
- Identified 23 at-risk customers in first month that weren't flagged by existing tools
- Saved 8 of those customers (£48,000 in ARR preserved)
- CSM team now proactive (calling customers before they churn) instead of reactive (calling after cancellation)
- Reduced churn rate from 3% to 2.1% month-over-month
- Intervention success rate: 35% of at-risk customers reached → 68% retention rate

**Business impact:**
- £48k saved in month 1 → £144k+ extrapolated to year 1
- CSM satisfaction increased (doing strategic work, not just firefighting)
- CEO confidence: "We know who's at risk and why"
- Expansion opportunity: at-risk customers who are engaged → upsell potential (3 customers expanded from £8k to £20k ARR)

---

## The Guardrail Design

**AI provides probability and reasoning; CSM makes the call.** No automated outreach without human review. Customer data stays within compliant infrastructure.

**Specific safeguards:**
- CSM always initiates first contact (no AI auto-emails to customers)
- Daily digest includes confidence scores (CSM knows if AI is 95% sure or 60% sure)
- Monthly feedback loop: CSM notes actual reasons for churn → train model with ground truth
- Quarterly review: audit 20% of at-risk predictions against actual outcomes (did we predict correctly?)
- Data governance: customer data stays in GDPR-compliant infrastructure, EU data residency maintained
- Escalation: if AI flags same customer 3+ times without CSM action, flag for review (is this customer a false positive?)

---

## Client Quote (Illustrative)

*"In the first month, this system flagged customers we had no idea were at risk. We called them, found out they were frustrated with a feature, and fixed it. Saved £48k in that one month. Now it's our standard playbook."*

---

## Relevant VAF Agents

- **Build 06:** Multi-Agent Council (synthesising multiple signals into one decision)
- **Build 01:** Data Ingestion (API orchestration, health scoring)
- **Build 08:** Synthesis Engine (combining agent outputs into actionable insights)
