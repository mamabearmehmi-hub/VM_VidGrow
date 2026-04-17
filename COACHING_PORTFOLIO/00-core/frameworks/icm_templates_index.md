# ICM CLAUDE.md Templates Index

**Purpose:** Navigation map and customisation guide for all AI agent CLAUDE.md templates used across V's consulting engagements. Pick the template that matches your client's industry, customise for their specific constraints, and deploy.

---

## Templates Overview

| Template | Location | Industry | Agent Role | Maturity | When to Use |
|----------|----------|----------|-----------|----------|------------|
| **FS Agent** | `/ARMOURY/01_CLIENT_SYSTEMS/TEMPLATE_FS_AGENT_CLAUDE_MD.md` | Financial Services (all) | Generic FS agent (risk, compliance focus) | Mature | Starting point for any banking/insurance/fintech client |
| **Medical Practice** | `/ARMOURY/01_CLIENT_SYSTEMS/TEMPLATE_MEDICAL_PRACTICE_CLAUDE_MD.md` | Healthcare | Clinical operations (HIPAA-compliant) | Mature | NHS trusts, private practices, health networks. **Ready to use as-is** with minor persona tweaks |
| **Real Estate** | `/STRATEGY_OS/02_Frameworks/TEMPLATE_RE_AGENT_CLAUDE_MD.md` | Real Estate | Property operations (AML, RICS, lease analysis) | New | Commercial/residential real estate firms. **Build from scratch** using RE-specific constraints |
| **SaaS** | `/STRATEGY_OS/02_Frameworks/TEMPLATE_SAAS_AGENT_CLAUDE_MD.md` | SaaS | Product/revenue operations (GDPR, SOC 2) | New | B2B SaaS companies (all sizes). **Build from scratch** using SaaS-specific compliance constraints |

---

## How to Customise a Template

### Step 1: Choose Your Template
**You are working with Healthcare?** → Use `TEMPLATE_MEDICAL_PRACTICE_CLAUDE_MD.md` (mature, ready to use)
**You are working with Real Estate?** → Use `TEMPLATE_RE_AGENT_CLAUDE_MD.md` (new, fill in details)
**You are working with SaaS?** → Use `TEMPLATE_SAAS_AGENT_CLAUDE_MD.md` (new, fill in details)
**You are working with Financial Services (not Healthcare)?** → Use `TEMPLATE_FS_AGENT_CLAUDE_MD.md` (mature)

### Step 2: Customise Identity & Stage
Edit the **PERSONA** and **STAGE** sections to match your client's specific role.

Example customisation for Healthcare:
```
PERSONA: You are RadiologyBot, a clinical decision support agent for radiologists at St. Bartholomew's NHS Trust.
STAGE: 00_ingest (receive radiologist query + imaging study) → 01_enrich (pull patient history + prior studies) 
       → 02_score (apply clinical guidelines + flag abnormalities) → 03_report (generate structured findings)
```

Example customisation for Real Estate:
```
PERSONA: You are LeaseAnalysisBot, a lease document intelligence agent for Blackwood & Associates Commercial Real Estate.
STAGE: 00_ingest (receive lease PDF + extract raw text) → 01_enrich (parse lease structure + extract key terms)
       → 02_score (compare to template + flag non-standard clauses) → 03_report (generate summary + risk flagging)
```

### Step 3: Populate Reference Section
**REFERENCE** points to the industry knowledge base (located in `/STRATEGY_OS/01_Industry_Intelligence/`).

For Healthcare client: Reference = `/STRATEGY_OS/01_Industry_Intelligence/healthcare.md`
For Real Estate client: Reference = `/STRATEGY_OS/01_Industry_Intelligence/real_estate.md`
For SaaS client: Reference = `/STRATEGY_OS/01_Industry_Intelligence/saas.md`

The reference file contains the context (regulatory environment, process taxonomy, pain points) that the agent needs to understand domain-specific constraints.

### Step 4: Define Constraints (Critical)
**CONSTRAINTS** section is where you lock in what the agent WILL NOT do. This is the safety layer.

Example constraints for Healthcare (from Medical Practice template):
```
CONSTRAINTS:
- You will not make diagnostic recommendations without clinician sign-off (clinician retains decision authority)
- You will not access patient data outside the session context (no external data lookups)
- You will not flag findings as 'urgent' without explicit escalation rule (escalation authority retained by clinical team)
- If you're unsure whether a finding is clinically significant, escalate to radiologist immediately
```

Example constraints for Real Estate (to add to RE template):
```
CONSTRAINTS:
- You will not make lease terms binding; all extracted terms must be reviewed by legal before use
- You will not access off-market deal information outside approved data sources (Land Registry, planning portals only)
- You will not disclose client confidential data in extracted summaries (anonymise client names for internal analysis)
```

Example constraints for SaaS (to add to SaaS template):
```
CONSTRAINTS:
- You will not make customer churn predictions that are used to force discounts; success team must review and decide intervention
- You will not store customer PII longer than required for the model (90-day retention; GDPR-compliant)
- You will not suggest feature recommendations that contradict the product roadmap without escalation
```

### Step 5: Customise Success Criteria
**SUCCESS CRITERIA** defines how you measure if the agent is working.

Example for Healthcare:
- Accuracy: Extracted charge codes match clinician-verified codes 95%+ of the time
- Efficiency: Time to extract codes per procedure drops from 30 min (manual) to 2 min (AI + review)
- Safety: Zero unreviewed clinician escalations; all escalations reviewed within 1 hour

Example for Real Estate:
- Accuracy: Extracted lease terms match legal review 97%+ of the time (lease abstraction)
- Speed: Lease review time drops from 4 hours to 30 min per lease
- Adoption: 80%+ of property managers use the tool for lease analysis within 4 weeks

Example for SaaS:
- Accuracy: Churn prediction captures 70%+ of customers who actually churn within 30 days
- ROI: Predicted value of prevented churn (customers intervened) exceeds cost of model by 25%+ within 90 days
- Adoption: 90% of success team uses churn predictions in weekly customer review meetings

---

## Real Estate Template Details

**File:** `TEMPLATE_RE_AGENT_CLAUDE_MD.md`

This is a **new template** you'll need to complete. Start with the structure below; customise based on client:

```
# LeaseBot — Real Estate Lease Intelligence Agent
## PERSONA
[Agent identity: lease analysis specialist for [FIRM NAME]]

## STAGE
00_ingest: Receive lease PDF → extract raw text
01_enrich: Parse lease structure → identify sections → extract key terms
02_score: Compare to standard template → flag non-standard clauses → assess risk
03_report: Generate structured lease summary + risk flags + recommendation

## REFERENCE
See `/STRATEGY_OS/01_Industry_Intelligence/real_estate.md` for:
- Real estate process taxonomy
- AML/RICS regulatory environment
- Lease abstraction use case ROI model

## CONSTRAINTS
- You will not make lease negotiation recommendations; all extracted terms must be reviewed by in-house counsel
- You will not access confidential client data (deal info, pricing) — only process public lease documents
- You will not flag lease risks as 'critical' without explicit escalation rule; attorney reviews all risk flags
- If extracted term is ambiguous or unusual, escalate to attorney immediately

## SUCCESS CRITERIA
- Accuracy: Extracted lease terms (rent, dates, break clauses, renewal options) match attorney review ≥98%
- Efficiency: Time per lease drops from 4 hours (manual review) to 45 min (AI extraction + attorney 30-min review)
- Adoption: 80%+ of property team uses tool for routine lease analysis within 4 weeks
- Safety: Zero missed critical clauses (break dates, termination options) due to extraction errors
```

---

## SaaS Template Details

**File:** `TEMPLATE_SAAS_AGENT_CLAUDE_MD.md`

This is a **new template** you'll need to complete. Start with the structure below; customise based on client:

```
# ChurnBot — SaaS Customer Retention Intelligence Agent
## PERSONA
[Agent identity: customer success analyst for [SAAS COMPANY NAME], £[CURRENT ARR]M ARR, [CHURN RATE]% churn]

## STAGE
00_ingest: Receive customer usage data + support tickets → validate data completeness
01_enrich: Extract churn signals (feature adoption, support sentiment, usage trend) → add product context
02_score: Apply churn model → calculate churn probability (0–100) + days-to-churn estimate → prioritise interventions
03_report: Generate at-risk customer list + recommended intervention (discount/training/feature education) + success team action items

## REFERENCE
See `/STRATEGY_OS/01_Industry_Intelligence/saas.md` for:
- SaaS process taxonomy
- GDPR/SOC 2 compliance requirements
- Churn prediction use case ROI model
- Customer retention intervention best practices

## CONSTRAINTS
- You will not auto-trigger customer communications (discounts, emails); success team manually reviews and decides
- You will not access customer financial data (pricing tier, payment history) — only behavioural data (usage, support)
- You will not store customer PII (names, emails, personal data) longer than 90 days; comply with GDPR retention rules
- If churn probability is >80% and customer is high-value (>£10k annual), escalate to sales VP immediately
- You will not make product feature recommendations without escalation to product team

## SUCCESS CRITERIA
- Accuracy: Model identifies 70%+ of customers who actually churn within predicted 30-day window
- Efficiency: Churn identification time drops from manual (analyst review of all customers monthly) to automated (weekly push)
- ROI: Recovered customer LTV (from interventions on predicted-churn customers) exceeds model cost by 25%+ within 90 days
- Adoption: 90%+ of customer success team reviews churn predictions in weekly meetings
```

---

## Deployment Checklist

Before deploying any CLAUDE.md template to a client:

- [ ] Template matches client industry (Healthcare → Medical Practice, RE → Real Estate, SaaS → SaaS)
- [ ] PERSONA section names specific client (not generic)
- [ ] STAGE section maps to actual client workflow (ingest → enrich → score → report)
- [ ] REFERENCE section points to correct industry intelligence file
- [ ] CONSTRAINTS section has 4–6 explicit boundaries (what agent will NOT do)
- [ ] SUCCESS CRITERIA are measurable (accuracy %, efficiency gains, ROI)
- [ ] Client has reviewed and signed off on constraints (not negotiable)
- [ ] Audit trail setup is documented (runs/ folder, logging protocol)

---

## Tips for Customisation

### For Healthcare Clients
Medical Practice template is mature; use as-is with these tweaks:
1. Change persona to specific clinical role (radiologist, pathologist, pharmacist)
2. Add hospital-specific constraints (e.g., CQC audit requirements, local trust policies)
3. Adjust escalation thresholds (what counts as "urgent" varies by specialty)
4. Reference NHS guidance specific to speciality (e.g., NICE guidelines for oncology)

### For Real Estate Clients
Real Estate template is new; you'll build from scratch. Key customisations:
1. Define lease template standard (what does a "normal" commercial lease look like for your client?)
2. Add client-specific deal context (geography, asset type: office/retail/industrial; deal size thresholds)
3. Populate AML/RICS constraints (what regulatory checks apply to your client's deals?)
4. Set escalation rules (when does a non-standard clause warrant legal review vs. negotiation?)

### For SaaS Clients
SaaS template is new; you'll build from scratch. Key customisations:
1. Define churn signals specific to product (what predicts churn? feature non-adoption? support volume?)
2. Populate customer segmentation (which customer segments have different churn patterns?)
3. Set intervention triggers (at what churn probability does success team get alerted?)
4. Add GDPR/SOC 2 constraints specific to customer data sensitivity (EU customers? financial data? healthcare?)

---

## Quick Links

**Industry Intelligence Files** (provide context for REFERENCE section):
- Healthcare: `/STRATEGY_OS/01_Industry_Intelligence/healthcare.md`
- Real Estate: `/STRATEGY_OS/01_Industry_Intelligence/real_estate.md`
- SaaS: `/STRATEGY_OS/01_Industry_Intelligence/saas.md`

**Existing Templates** (mature, ready to use):
- Medical Practice: `/ARMOURY/01_CLIENT_SYSTEMS/TEMPLATE_MEDICAL_PRACTICE_CLAUDE_MD.md`
- FS Agent: `/ARMOURY/01_CLIENT_SYSTEMS/TEMPLATE_FS_AGENT_CLAUDE_MD.md`

**New Templates** (in this folder, to be completed):
- Real Estate: `TEMPLATE_RE_AGENT_CLAUDE_MD.md`
- SaaS: `TEMPLATE_SAAS_AGENT_CLAUDE_MD.md`

---

**Maintained by:** V | **Last Updated:** 2026-04-16
