# STRATEGY_OS — V's AI Strategy Consulting Reference Library

**Status:** Production-ready | **Last Updated:** 2026-04-16

---

## What's Inside

V's complete reference library for AI strategy consulting at enterprise clients. Three industries covered: **Healthcare**, **Real Estate**, **SaaS**. Includes industry intelligence, objection handling frameworks, and customisable AI agent templates.

### 01_Industry_Intelligence/
Deep research files on three industries. Each file (~15KB, consultant-grade):
- **healthcare.md:** NHS/private health sector. Industry overview, 32-process taxonomy, top 10 AI use cases, 5 kill criteria, 8-point skeptic map with killer responses
- **real_estate.md:** Commercial and residential real estate. RICS/AML compliance, 31-process taxonomy, top 10 use cases (lease abstraction, lead generation, AML screening), kill criteria, skeptic map
- **saas.md:** B2B SaaS market. GDPR/SOC 2 compliance, 32-process taxonomy, top 10 use cases (churn prediction, lead scoring, code review), kill criteria, skeptic map

**Use case:** Reference during client workshops. V picks up the file for her specific industry, reads the process taxonomy + top 10 use cases + skeptic map, and uses exact talking points during pitches.

### 02_Frameworks/
ICM CLAUDE.md templates for AI agents, plus an index. Three components:

1. **icm_templates_index.md:** Navigation map of all templates (mature and new). Shows which template to use for which industry. Explains how to customise each template (persona, stage, reference, constraints, success criteria)

2. **TEMPLATE_RE_AGENT_CLAUDE_MD.md:** New template for Real Estate AI agents (lease abstraction, lead generation). Full 4-stage architecture (Ingest → Enrich → Score → Report). Includes example constraints, success criteria, deployment checklist. Ready to customise for specific RE firm.

3. **TEMPLATE_SAAS_AGENT_CLAUDE_MD.md:** New template for SaaS AI agents (churn prediction, retention). Same 4-stage architecture. Includes GDPR/SOC 2 compliance constraints, success criteria, example customisation for specific SaaS company.

**Use case:** When building a custom AI agent for a client, start with the template matching their industry. Fill in client name, asset type, constraints, and success criteria. Deploy.

### 04_Scenario_Simulators/
Three complete roleplay prompts. Each is a detailed character you paste into Claude to practice pitching before a real client call.

1. **skeptical_cfo_healthcare.md:** Dr. Margaret Chen, CFO at NHS trust, 58, skeptical of vendors. Her fears: patient safety, data security, staff resistance, wasted money, regulatory risk. Includes 6 killer talking points (charge capture ROI, patient safety, staff adoption, regulatory safety, vendor lock-in risk, board trust recovery) + objection comebacks + victory condition.

2. **skeptical_md_real_estate.md:** Robert Blackwood, Partner at £200M AUM commercial RE firm, 52, burned by PropTech before. Fears: client relationship disruption, deal confidentiality, staff threat, integration nightmare, hype. Includes 6 killer talking points (lead generation, lease abstraction, team expertise, data security, data quality, ROI recovery) + objection comebacks + victory condition.

3. **skeptical_ceo_saas.md:** James Park, CEO of £5M ARR SaaS company, 38, in survival mode. Fears: engineering distraction, false promises, cash burn, opportunity cost, GDPR liability. Includes 6 killer talking points (churn prediction, lead scoring, code review productivity, GDPR compliance, constrained scope, competitive positioning) + objection comebacks + victory condition.

**Use case:** Before a real client call with a similar executive, open the matching scenario simulator in Claude. Practice the conversation. Use the talking points and learn the comebacks. V gets 3–5 practice rounds before the real call.

---

## How to Use in a Workshop / Client Call

### Scenario 1: V is Preparing for a Client Call
**Client:** Healthcare CFO, skeptical, budget-conscious
1. Open: `04_Scenario_Simulators/skeptical_cfo_healthcare.md`
2. Copy the **Prompt** section into Claude and roleplay (2–3 rounds)
3. Note the killer talking points that worked
4. Reference: `01_Industry_Intelligence/healthcare.md` → read the top 10 use cases + skeptic map
5. Call client confidently with exact talking points

### Scenario 2: V is Mid-Workshop, Client Asks a Tough Question
**Client:** "Our data is a mess. EHRs are fragmented. Will AI even work?"
1. Ref: `01_Industry_Intelligence/healthcare.md` → Skeptic Map, Objection 3
2. Use exact killer response: "That's correct — and it's fixable. Stage 1 (Ingest) cleans it..."
3. Cite proof point: "NHS England data standards project expects to standardise coding; AI vendors already support this"

### Scenario 3: V is Building a Custom AI Agent for a Real Estate Client
**Task:** Create a lease abstraction bot for Savills
1. Start with: `02_Frameworks/TEMPLATE_RE_AGENT_CLAUDE_MD.md`
2. Customise PERSONA, STAGE, REFERENCE, CONSTRAINTS, SUCCESS_CRITERIA for Savills
3. Use example customisation at bottom of template as guide
4. Deploy to production with Savills' live lease data

### Scenario 4: V needs to understand an industry before calling a prospect
**Prospect:** SaaS CFO at £10M ARR company
1. Read: `01_Industry_Intelligence/saas.md` (20 min read)
2. Focus on: Top 10 use cases (which would fit this company's ARR?) + Skeptic Map + Kill Criteria
3. Prepare 2–3 specific use cases she can pitch confidently
4. Call with credibility: V has done her homework on the SaaS market

---

## File Sizes & Reading Times

| File | Size | Read Time | Best For |
|------|------|-----------|----------|
| healthcare.md | 18KB | 25 min | Deep knowledge, all 8 objections answered |
| real_estate.md | 17KB | 25 min | Deep knowledge, all 8 objections answered |
| saas.md | 19KB | 25 min | Deep knowledge, all 8 objections answered |
| TEMPLATE_RE_AGENT_CLAUDE_MD.md | 12KB | 20 min | Building a lease automation agent |
| TEMPLATE_SAAS_AGENT_CLAUDE_MD.md | 13KB | 20 min | Building a churn prediction agent |
| icm_templates_index.md | 6KB | 10 min | Quick reference on template choices |
| skeptical_cfo_healthcare.md | 9KB | Roleplay (15 min real time) | Practice before healthcare CFO call |
| skeptical_md_real_estate.md | 9KB | Roleplay (15 min real time) | Practice before RE partner call |
| skeptical_ceo_saas.md | 8KB | Roleplay (15 min real time) | Practice before SaaS CEO call |

---

## Key Features

### Industry Intelligence Files
✓ **Industry overview:** Market size, key players, AI maturity, regulatory environment
✓ **Full process taxonomy:** 30+ processes per industry, pain level & AI potential for each
✓ **Top 10 AI use cases:** Ranked by ROI. Each includes: problem solved, AI approach, cost range, typical ROI, timeline, real-world example, V's killer talking point
✓ **Kill criteria:** 5 specific reasons NOT to use AI in this industry (helps position when to say "no")
✓ **The Skeptic Map:** 8 common objections + data-backed responses + proof points (exact words V should use)
✓ **Regulatory pointers:** Compliance frameworks that apply

### Scenario Simulators
✓ **Realistic character:** Based on actual profiles (CFO burned by bad tech, RE partner relationship-focused, SaaS CEO in survival mode)
✓ **6 killer talking points:** Data-backed responses with proof points. Ready to copy/paste into conversation
✓ **Objection comebacks:** 4–5 expected pushbacks per scenario + exact responses
✓ **Victory condition:** Clear definition of "win" (pilot agreement, use case commitment, contract signature)
✓ **Real conversation flow:** Includes initial skepticism, gradual buy-in, final objection, and close

### ICM Templates
✓ **4-stage architecture:** Ingest (validate data) → Enrich (extract signals) → Score (rank/threshold) → Report (action for client)
✓ **Detailed constraints:** What the agent will NOT do (safety boundaries)
✓ **Success criteria:** Measurable outcomes (accuracy %, efficiency gain, ROI)
✓ **Compliance-first:** GDPR, HIPAA, AML, SOC 2, regulatory constraints baked in
✓ **Customisation guide:** How to populate PERSONA, REFERENCE, CONSTRAINTS for specific client
✓ **Deployment checklist:** Step-by-step before going live

---

## Quick Navigation

**"I have a call with a healthcare CFO in 2 hours. What do I read?"**
→ `01_Industry_Intelligence/healthcare.md` (25 min) + `04_Scenario_Simulators/skeptical_cfo_healthcare.md` (15 min roleplay) = 40 min total. Do this 1 hour before call. Ready.

**"I need to build a lease extraction bot for a real estate client. Where do I start?"**
→ `02_Frameworks/TEMPLATE_RE_AGENT_CLAUDE_MD.md` (20 min to read) + customise PERSONA/CONSTRAINTS (30 min). Use example at bottom of template as guide.

**"A prospect says 'we already use Zendesk/Intercom. Why would we need AI?' How do I respond?"**
→ `01_Industry_Intelligence/saas.md` → Skeptic Map → Objection 1. Copy/paste the killer response.

**"I don't know if an AI project is right for this client. How do I figure it out?"**
→ Read the **Kill Criteria** section in the relevant industry file (healthcare.md, real_estate.md, or saas.md). If 2+ of the 5 kill criteria apply to the client, it's not a good fit.

**"I want to practice pitching before my next client call."**
→ Pick the matching scenario simulator (skeptical_cfo_healthcare.md, skeptical_md_real_estate.md, or skeptical_ceo_saas.md). Copy the Prompt into Claude. Roleplay 2–3 rounds. Learn the talking points.

---

## Compliance & Data Handling

All files are **client-grade reference material**, ready to share with clients:
- ✓ **No confidential data:** No specific client names or deal details
- ✓ **No proprietary methods:** Frameworks are industry-standard, referenced from published research
- ✓ **Citations:** All statistics reference source type (McKinsey 2024, KPMG report, etc.) even if approximate
- ✓ **Safe for handoff:** V can put these in a client folder; they won't expose sensitive information

---

## Maintenance & Updates

- **Quarterly review:** Every Q2, Q3, Q4, Q1, check if kill criteria or skeptic map items are still valid
- **Annual regulatory update:** Industry compliance landscape evolves (GDPR → AI Act, RICS updates, FCA guidance); review and refresh annually
- **Proof points:** As V closes deals or runs pilots, update the "real-world example" sections with anonymised client results
- **Template versioning:** When you customise a template for a client, save it as `CLIENT_NAME/CLAUDE.md` in your project folder (don't overwrite the template)

---

## Questions?

**"Is there a template for my specific industry (not healthcare/RE/SaaS)?"**
→ Not yet. But the template structure (4-stage ICM architecture, constraints, success criteria) is portable. Email V if a new industry is needed.

**"Can I modify these files?"**
→ Yes. They're living documents. Add local knowledge, update for your client context, version control in git. But maintain the core structure (industry overview, process taxonomy, top 10 use cases, skeptic map) for consistency.

**"How do I measure if a scenario simulator practice was useful?"**
→ Track: Did you use the talking points in the real call? Did the client say "yes" faster than you expected? Did you feel confident answering objections? If yes to all three, the practice worked.

---

**Maintained by:** V | **Last Updated:** 2026-04-16 | **Status:** Production-ready for consulting delivery
