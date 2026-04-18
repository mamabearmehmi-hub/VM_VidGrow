# ARMOURY — Master Asset Index

**V's complete library of reusable templates, systems, and sales assets.**

Jarvis reads this file first when asked about existing assets.
Every new client engagement starts by searching this index, not starting from scratch.

---

## How to Use This Index

**When V says:** "I've won a contract with [client]"  
**Jarvis does:** Scans this index → finds closest template → generates custom workspace

**When V says:** "Find me a template for [type of client]"  
**Jarvis does:** Reads INDEX.md → points to exact file → offers to customise

**When V says:** "Hi Jarvis, what do I have for medical practices?"  
**Jarvis does:** Returns: `01_CLIENT_SYSTEMS/TEMPLATE_MEDICAL_PRACTICE_*` (3 files)

---

## 01 — CLIENT SYSTEMS (Templates per client type)

| File | What It Is | When to Use |
|---|---|---|
| `TEMPLATE_MEDICAL_PRACTICE_CLAUDE_MD.md` | Complete brand voice + system rules for a concierge medical/wellness practice | Won a healthcare, wellness, or med-spa contract |
| `TEMPLATE_MEDICAL_PRACTICE_CONTENT_SYSTEMS.md` | 5 template families (newsletter, blog, SOP, marketing, internal comms) for medical practice | Same as above — deliver alongside CLAUDE.md |
| `TEMPLATE_MEDICAL_PRACTICE_GETTING_STARTED.md` | Staff training guide: how to use the system day 1 | Include in every medical practice handover |
| `TEMPLATE_FS_AGENT_CLAUDE_MD.md` | Pre-filled CLAUDE.md for FS compliance agents (trading, audit, risk) | Won an FS agent build contract |
| `TEMPLATE_SKILL_CREATOR.md` | Pattern extraction template — turns agent logic into reusable skills | Every agent delivery (Phase 1 handover) |
| `TEMPLATE_CLIENT_ONBOARDING_SECOND_BRAIN.md` | 4-week onboarding playbook for second-brain setup | Signed a Knowledge Engineering retainer |
| `voiceagent-platform/` | **Phase 2 AI voice receptionist platform** — full codebase (Twilio+Claude+Calendar). Config-driven, 4-stage pipeline. Med spa first, reuse for any use case. Callable skill: `/voiceagent-platform` | Won any voice agent / AI receptionist contract |

**How to customise:**
1. Jarvis reads closest template
2. V provides: client name, industry, specific needs
3. Jarvis outputs: customised version
4. V reviews (10 min) → sends to client

---

## 02 — SALES PACK (Everything needed to sell and close)

| File | What It Is | When to Use |
|---|---|---|
| `COLD_DM_SCRIPTS.md` | 4 DM versions (technical, GTM, partner, FS compliance) + follow-up + objection handlers | Tomorrow morning. Any new outreach. |
| `LOOM_DEMO_SCRIPT.md` | 5-min Loom video script (problem → solution → proof → offer → CTA) | Record once, link in every cold DM |
| `SELL_SHEET.html` | Professional 1-pager (pricing, ROI, differentiators, CTA) | Send after prospect replies to DM |
| `ROI_CALCULATOR.html` | Second-brain agent ROI (3 tabs: engineering, compliance, enterprise) | Use in discovery call + send with proposal |
| `ROI_CALCULATOR_AGENTS.html` | Agent ROI (compliance auditor, ConsultOS, V Enterprise AI) | Use for FS/agent-specific prospects |
| `EXAMPLE_RESPONSE_MEDICAL_PRACTICE.md` | Full proposal response for Total Medical & Wellness | Adapt for any wellness/medical/content prospect |

**How to use in a live prospect conversation:**
- Prospect replies to DM → send `SELL_SHEET.html`
- Prospect asks for ROI → open `ROI_CALCULATOR.html` together
- Prospect wants to see an example → use `EXAMPLE_RESPONSE_MEDICAL_PRACTICE.md` as starting point
- Cold outreach → use `COLD_DM_SCRIPTS.md` (pick version by persona)

---

## 03 — TEACHING (Coaching curriculum)

| File | What It Is | When to Use |
|---|---|---|
| `MODULE_6WEEK_SECOND_BRAIN.md` | Full 6-week bootcamp (week-by-week, live demos, assignments, pricing) | Launching second-brain bootcamp, pitching group coaching |

**Pricing from this module:** £2,500 group / £5,000 1:1 / £15,000 VIP / £25k corporate

---

## 04 — VISUALS (For Looms, decks, social posts)

| File | What It Is | When to Use |
|---|---|---|
| `01_six_pillars.png` | V's 6 coaching pillars visual | LinkedIn posts, teaching slides, proposals |
| `02_icm_layers.png` | ICM 4-layer architecture diagram | Every client pitch (shows the methodology) |
| `03_second_brain_flow.png` | 5-tool second-brain system diagram | Loom demos, sales calls, proposals |
| `04_agent_pipeline.png` | ICM 4-stage pipeline (Ingest → Enrich → Score → Report) | Agent delivery proposals, technical clients |
| `05_roi_waterfall.png` | Year 1 ROI waterfall (£382k net benefit) | Every discovery call with CFO or budget holder |

---

## 05 — COMMERCIAL (Pricing and contracts)

| File | What It Is | When to Use |
|---|---|---|
| `COMMERCIAL_PACK.html` | 4-tab pack: onboarding playbook, Why V, SOW template (3 tiers + second-brain tier), case study template | Every proposal. Send before signing. |

**Pricing in SOW:**
- Standard retainer: £800 / £1,500 / £3,000/month
- Second-brain add-on: £1,500 / £2,500 / £3,500/month
- Project handover: £5k–25k (depends on scope)

---

## 06 — BRAND VOICE (V's own identity rules)

| File | What It Is | When to Use |
|---|---|---|
| `V_COACHING_DECISIONS.md` | V's persistent coaching + sales decision memory | Loaded automatically in every session |

---

## 07 — SECOND BRAIN (How to teach and sell it)

*(Add files here as they're created)*

---

## 08 — AGENTS (JARVIS_HQ/DIGITAL_WORKFORCE/)

Production agents — all have CLAUDE.md, agent.py, demo/, Loom scripts ready.

### Flagship Pipeline Product (£10-15k deployment + £2k/mo retainer)
**Signal Intelligence → Bridge Agent → Ghost SDR → Review UI**
Full automated outreach pipeline: monitors buying signals → scrapes real prospects via Apollo API → scores against ICP → writes personalised emails → client reviews in browser → exports to Smartlead.
Pitch: "My system listens to the news, finds who's feeling the pain, writes the solution, and puts you in control of send."
Cold email: see `OUTREACH_SYSTEM/COLD_EMAIL_AND_LINKEDIN_TEMPLATES.md` → section "Full Pipeline"

| Agent | Niche | Sell Price | Loom | Status |
|---|---|---|---|---|
| **Full Pipeline** | All (outreach + intelligence) | **£10-15k + £2k/mo** | ❌ Record Loom 2 | Production |
| compliance-auditor | Financial Services | £3-5k + £1k/mo | ✅ [Recorded](https://www.loom.com/share/b72668d35eb34728acfcf5d6b3190077) | Production |
| ghost_sdr_agent | All (outreach) | £2-3k/mo service | ❌ Record Loom 2 | Production |
| signal-intelligence | All (content/research) | component of pipeline | ❌ | Production |
| bridge-agent | All (prospect sourcing) | component of pipeline | ❌ | Production |
| lead-gen | All (sales) | component of pipeline | ❌ | Production |
| rfp-factory | Consulting/freelance | £2-5k | ✅ Ready | Production |
| coaching-pipeline | Teaching | internal use | ✅ Ready | Production |
| data-product-steward | Enterprise data | £5-8k | ✅ Ready | Production |
| deal-desk-guardian | Sales ops | £3-5k | ✅ Ready | Production |
| knowledge-resurrector | Enterprise knowledge | £4-8k | ✅ Ready | Production |
| tech-debt-mapper | Engineering teams | £3-6k | ✅ Ready | Production |
| seo-intelligence | Content/marketing | £2-4k | ✅ Ready | Production |
| librarian_agent | System management | internal | — | Prompt-only |
| sgt-major | Quality enforcement | internal | — | Prompt-only |
| **voiceagent-platform** | **AI receptionist (med spa, RE, outbound)** | **£4k setup + £1.5k/mo** | ❌ Record demo | **Phase 2 — Production** |

**Trigger:** "Sakura, run [agent name] demo" → opens LOOM_RECORDING_PACK.md for that agent

---

## 09 — CONTENT ENGINE (ARMOURY/09_CONTENT_ENGINE/)

| Asset | Path | Purpose |
|---|---|---|
| Animation Studio | ANIMATION/ | Remotion + Seedance video pipeline: Script→Spec→Build→Render |
| Spec Templates | ANIMATION/specs/ANIMATION_SPEC_TEMPLATES.md | Beat-map templates for animating any script |
| Content Pipeline | ANIMATION/CONTENT_PIPELINE_WORKFLOW.md | Script→Spec→Build→Distribute folder structure |
| Production CLAUDE.md Examples | ANIMATION/PRODUCTION_CLAUDE_MD_EXAMPLES.md | 5 real setups to copy and adapt |
| JEVanClief Workspace Blueprint | ANIMATION/workspace-blueprint/ | 3-layer routing architecture (writing-room, production, community) |
| JEVanClief Skills Field Manual | ANIMATION/JVCLIEF_SKILLS_FIELD_MANUAL.pdf | Complete skills reference manual |

---

## 10 — OUTREACH SYSTEM (ARMOURY/OUTREACH_SYSTEM/)

| Asset | Purpose | Use When |
|---|---|---|
| OUTREACH_FRAMEWORK.md | 3-funnel strategy overview | Planning outreach for the week |
| UPWORK_PITCH_TEMPLATES.md | 6 templates (FS, healthcare, general, specialist) | Submitting Upwork pitches (5/day target) |
| COLD_EMAIL_AND_LINKEDIN_TEMPLATES.md | Cold email sequences + LinkedIn DM variants + follow-ups | Daily cold outreach |
| LEADS_TRACKER.md | Live pipeline: warm/demo/deals/closed | Update daily, review Friday |
| LOOM_COLD_OUTREACH_10.md | 10 outreach messages + 5 Loom video scripts | Recording demos + sending with Loom links |

**5 Looms ready to record:** Compliance Auditor, Ghost SDR, Sakura System, Aladdin Parser, ICM Teaching

---

## 11 — SKILLS (.claude/skills/)

Sakura can trigger any of these by name.

| Skill | Trigger | What it produces |
|---|---|---|
| ba-agent | "BA: write BRD" / "Level 0" | BRD, FRD, Architecture doc, MARP slides |
| ba-agent-builder | "BA Builder: interview me" | 5-file personalised BA agent (soul/skill/memory/manifest/templates) |
| marp-slides | "MARP: [topic]" / "slides" | MARP .md presentation ready to render in VS Code |
| playwright-browser | "screenshot" / "automate" | Browser automation scripts (Python) |
| seedance2-director-v2 | "Seedance prompt" / "animate" | Ready-to-paste Seedance 2.0 video prompts |
| teaching-module-generator | "teaching module on [topic]" | MARP deck + 10-min script + exercises + handout |

---

## CALLABLE PLUGINS (install once → call in Claude Code)

Install ARMOURY as local plugin:
```bash
claude plugins install /Users/mcmehmios/ARMOURY
```

Then call via `/skill-name` in any Claude Code session.

| Skill Name | Call With | What It Does |
|---|---|---|
| `voiceagent-platform` | `/voiceagent-platform` | Full deploy guide: copy platform, customise config, test, ship |
| `voiceagent-deploy` | `/voiceagent-deploy` | Quick client setup: asks for client name → generates config + .env.example |

**Platform code:** `01_CLIENT_SYSTEMS/voiceagent-platform/` (Phase 2, production-ready, 2026-04-18)

---

## 12 — TEACHING MODULES (COACHING/CURRICULA/)

All modules are MARP-renderable. Open in VS Code with Marp extension → preview → teach.

| Module | File | Format | Status |
|---|---|---|---|
| ICM for Roger | ICM/ICM_MODULE_FOR_ROGER.md | MARP 40 slides, dark theme | ✅ Complete |
| VS Code / Git / GitHub for Roger | ICM/ROGER_TOOLKIT_VS_CODE_GIT_GITHUB.md | MARP 20 slides, purple theme | ✅ Complete |
| Claude April 2026 Updates | CLAUDE_UPDATES/CLAUDE_APRIL_2026_MODULE.md | MARP 16 slides, dark theme | ✅ Complete |
| Episode 001: Three Primitives | ICM/EPISODE_001_DISPATCH_COMPUTER_USE.md | 10-min speaking script | ✅ Ready to record |
| Episode 002: Claude April 2026 | CLAUDE_UPDATES/EPISODE_002_CLAUDE_APRIL_2026.md | 10-min speaking script | ✅ Ready to record |
| 3-Track Coaching Framework | 3_TRACK_COACHING_FRAMEWORK.md | Reference / curriculum | ✅ Complete |
| 6-Week Second Brain Bootcamp | 6WEEK_SECOND_BRAIN_BOOTCAMP.md | Full curriculum | ✅ Complete |

**Generate on demand** (not yet written, use teaching-module-generator skill):
Ghost SDR · Compliance Auditor · Aladdin Parser · Medical Platform · Signal Intelligence · AI Scorecard · BA Agent Builder

---

## 13 — PACKAGES (ARMOURY/PACKAGES/)

Q-style quick-draw bundles. Sakura assembles these on trigger.

| Package | Trigger | Time | Output |
|---|---|---|---|
| 01_upwork_pitch | "applying to [job]" | 10 min | Customised pitch + bio + CV bullets |
| 02_client_won | "I won [client]" | 5 min | Full workspace setup |
| 03_content_day | "content day" | 15 min | Full day content plan |
| 04_discovery_call | "call with [company]" | 20 min | Company research + agenda + questions |
| 06_linkedin_post | "LinkedIn post on [topic]" | 5 min | Post + hook + image suggestion |
| 08_job_application | "applying for [role]" | 15 min | Cover letter + bio + work samples |
| WORKFLOW_STARTER_CLIENT_MANAGEMENT | "new client system" | 30 min | CLAUDE.md + folder structure |
| WORKFLOW_STARTER_CODE_PROJECT | "new repo structure" | 15 min | planning/src/docs/ops + CLAUDE.md |

---

## QUICK REFERENCE — Updated (V's Daily Use)

| Situation | Files to Use |
|---|---|
| Won a medical/wellness contract | `01_CLIENT_SYSTEMS/TEMPLATE_MEDICAL_PRACTICE_*` (all 3) |
| Won an FS agent contract | `01_CLIENT_SYSTEMS/TEMPLATE_FS_AGENT_CLAUDE_MD.md` |
| Need Upwork pitch now | `OUTREACH_SYSTEM/UPWORK_PITCH_TEMPLATES.md` — pick by niche |
| Need cold email now | `OUTREACH_SYSTEM/COLD_EMAIL_AND_LINKEDIN_TEMPLATES.md` |
| Prospect replied, wants to talk | `02_SALES_PACK/SELL_SHEET.html` + `ROI_CALCULATOR.html` |
| Record a Loom demo | `LOOM_RECORDING_PACK.md` — startup command + word-for-word script |
| Teach someone ICM | `COACHING/CURRICULA/ICM/ICM_MODULE_FOR_ROGER.md` (MARP) |
| Teaching VS Code/Git to Roger | `COACHING/CURRICULA/ICM/ROGER_TOOLKIT_VS_CODE_GIT_GITHUB.md` (MARP) |
| Need teaching module on [topic] | Say: "Sakura, teaching module on [topic]" → auto-generated |
| Build an animated video | `09_CONTENT_ENGINE/ANIMATION/` → CLAUDE.md → pipeline |
| New client workspace needed | "Sakura, I won [client]" → Package 02 |
| New repo/agent structure | `PACKAGES/WORKFLOW_STARTER_CODE_PROJECT.md` |

---

## Asset Creation Rules

**When to add to ARMOURY:**
- You've used a template more than once
- A client deliverable is generic enough to reuse
- A sales asset is ready to use without modification

**Format:** Always add a row to this INDEX.md when adding a new file.

**Naming convention:**
- `TEMPLATE_[INDUSTRY]_[TYPE].md` — client-facing
- `[TOOL]_[PURPOSE].md` — internal assets
- `MODULE_[TOPIC].md` — teaching
- Keep filenames SHORT and descriptive

---

## Quick Reference: "I need something for…"

| Situation | Files to Use |
|---|---|
| Won a medical/wellness contract | `01_CLIENT_SYSTEMS/TEMPLATE_MEDICAL_PRACTICE_*` (all 3) |
| Won an FS agent contract | `01_CLIENT_SYSTEMS/TEMPLATE_FS_AGENT_CLAUDE_MD.md` + `TEMPLATE_CLIENT_ONBOARDING_SECOND_BRAIN.md` |
| Cold outreach tomorrow | `02_SALES_PACK/COLD_DM_SCRIPTS.md` |
| Prospect replied, wants to talk | `02_SALES_PACK/SELL_SHEET.html` + `ROI_CALCULATOR.html` |
| Discovery call booked | `05_COMMERCIAL/COMMERCIAL_PACK.html` + visuals from `04_VISUALS/` |
| Proposal to write | `EXAMPLE_RESPONSE_MEDICAL_PRACTICE.md` (adapt) + `COMMERCIAL_PACK.html` (SOW) |
| Loom to record | `02_SALES_PACK/LOOM_DEMO_SCRIPT.md` + visuals 01–03 |
| Teaching second brain | `03_TEACHING/MODULE_6WEEK_SECOND_BRAIN.md` |
| Pricing question | `05_COMMERCIAL/COMMERCIAL_PACK.html` → SOW tab |

---

*Last updated: 2026-04-15*  
*Maintained by: V (quarterly) + Jarvis (adds new files automatically)*
