---
title: COACHING_PORTFOLIO Master Retrieval Index
owner: Vaishali Mehmi (V), Process Pro AI & Automation Solutions
purpose: Librarian's index — find any asset in under 30 seconds
version: 1.0
last_updated: 2026-04-17
status: ACTIVE
maintenance_cadence: Quarterly (first Monday of Q2, Q3, Q4, Q1)
---

# COACHING_PORTFOLIO Master Retrieval Index

**Purpose:** This index exists for one purpose: find any asset in under 30 seconds. It is the librarian's map.

**For:** V, coaches, clients, Claude agents (Librarian role).

---

## Section 1: Operating System Layer Map

| Layer | Name | Purpose | Status | File Count |
|-------|------|---------|--------|-----------|
| **00** | Core Governance | Doctrine, schema, agent roles, ICM masterclass | COMPLETE | 7 files |
| **01** | Domain Packs | Industry-specific asset packs (asset mgmt, healthcare, etc.) | ACTIVE | 1 file (asset mgmt) |
| **02** | Depth Levels | Future: L1/L2/L3 proficiency tracks | EMPTY | 0 files |
| **03** | Skills | Modular coaching skills (plan generator, reviewer, mapper) | ACTIVE | 3 files |
| **04** | Coaching Courses | 4 full curricula (CEO/Board, Founders, Dev Teams, BAs) | COMPLETE | 7 files |
| **05** | Evaluations | Rubrics + certification criteria | COMPLETE | 2 files |
| **06** | Self-Healing Inbox | Triage rules + intake template | COMPLETE | 2 files |
| **07** | Adapters | Client customizations (per-engagement) | EMPTY | TBD |
| **99** | Archive | Retired/superseded files | MINIMAL | 1 file (archived) |

**Total Active Assets:** 22 files across 8 layers  
**Total Structure Capacity:** 32 slots (room to grow)

---

## Section 2: Canonical Layer (00-core)

### Governance Files

#### CANONICAL_DOCTRINE.md
- **Path:** `COACHING_PORTFOLIO/00-core/CANONICAL_DOCTRINE.md`
- **Purpose:** Coaching constitution. 5 non-negotiable principles for all assets.
- **Key Facts:**
  - Principle 1: Evidence-grounded (no AI hype)
  - Principle 2: Context engineering (Karpathy, Liu et al)
  - Principle 3: U-shaped editing (threat/mitigation flow)
  - Principle 4: Stage contracts (explicit gates, client hand-off points)
  - Principle 5: Human review gates (escalation criteria)
- **Tags:** `governance`, `foundational`, `sign-off-required`

#### METADATA_SCHEMA.md
- **Path:** `COACHING_PORTFOLIO/00-core/METADATA_SCHEMA.md`
- **Purpose:** YAML frontmatter spec. Every asset must conform.
- **Key Fields:** title, owner, purpose, version, last_updated, tags, prerequisites, course_id, level (Aware/Competent/Proficient/Governing)
- **Use Case:** Enables keyword search, filtering by level, auto-linking between assets
- **Tags:** `schema`, `metadata`, `machine-readable`

#### AGENT_ROLES.md
- **Path:** `COACHING_PORTFOLIO/00-core/AGENT_ROLES.md`
- **Purpose:** 6 agent roles for the OS. Who can do what.
- **Roles:** Librarian (search/retrieve), Curator (quality gates), Builder (create), Evaluator (assess), Adapter (customize), Maintainer (version/archive)
- **Use Case:** Role-based access control; Claude agents use this to self-limit
- **Tags:** `governance`, `roles`, `access-control`

### ICM Masterclass Suite

#### ICM_Teaching_Masterclass.html
- **Path:** `COACHING_PORTFOLIO/00-core/ICM_Masterclass/ICM_Teaching_Masterclass.html`
- **Purpose:** Interactive teaching artifact. History 1972→2026, 5 principles, visual timeline.
- **Content:**
  - Era 1: Context machines (1972–2000)
  - Era 2: Prompt engineering (2020–2024)
  - Era 3: Stage contracts (2024–2026)
  - Interactive timeline with tooltips
- **Tags:** `teaching`, `history`, `foundational`, `interactive`

#### ICM_4Pass_Teaching_Guide.html
- **Path:** `COACHING_PORTFOLIO/00-core/ICM_Masterclass/ICM_4Pass_Teaching_Guide.html`
- **Purpose:** 4-tab interactive. Beginner→Expert progression.
- **Tabs:** Overview | Concepts | Practice | Mastery
- **Use Case:** Self-paced learning for new coaches
- **Tags:** `teaching`, `interactive`, `beginner→advanced`, `self-paced`

#### ICM_Concept_Map.html
- **Path:** `COACHING_PORTFOLIO/00-core/ICM_Masterclass/ICM_Concept_Map.html`
- **Purpose:** 6-zone visual concept map. Context engineering taxonomy.
- **Zones:** Foundation | Principles | Patterns | Anti-patterns | Tools | Case Studies
- **Tags:** `visual`, `concept-map`, `reference`

---

## Section 3: Domain Packs (01-domains)

### Asset Management Industry Pack

| Field | Content |
|-------|---------|
| **Path** | `COACHING_PORTFOLIO/01-domains/domain_asset_management.html` |
| **Purpose** | Industry-specific asset pack: domain knowledge + regulatory context + kill criteria |
| **Components** (6 modules) | • 60/30/10 breakdown (asset class distribution) • SMCR structure (compliance roles) • MiFID II requirements • Consumer Duty (FCA) • Stage contracts (client hand-offs) • Kill criteria (when ICM fails) |
| **Key Regulatory References** | FCA Consumer Duty (2023), SMCR regime, MiFID II/IID, EU AI Act (emerging) |
| **Target Buyer** | Asset management firms (tier 1 & 2) seeking AI governance frameworks |
| **Pricing Context** | £5–10k add-on to main coaching engagement; includes 1-week custom adaptation |
| **Tags** | `domain-pack`, `regulated`, `asset-mgmt`, `SMCR`, `FCA`, `MiFID-II` |

---

## Section 4: Skills (03-skills)

### Coaching Plan Generator

| Field | Content |
|-------|---------|
| **Path** | `COACHING_PORTFOLIO/03-skills/skill_coaching_plan_generator.md` |
| **Input Format** | Client brief (name, role, challenge, timeline, success criteria) |
| **Output Format** | Personalised 4-week coaching plan (modules, milestones, hand-off points) |
| **Primary Use Case** | Intake → Proposal stage (used by Librarian agent to respond to new enquiries) |
| **Connected Courses** | Course 1 (CEO/Board), Course 2 (Founders), Course 3 (Dev Teams) |
| **Tags** | `skill`, `plan-generator`, `intake`, `proposal` |

### Architecture Reviewer

| Field | Content |
|-------|---------|
| **Path** | `COACHING_PORTFOLIO/03-skills/skill_architecture_reviewer.md` |
| **Input Format** | AI setup description (tech stack, data pipeline, governance, escalation rules) |
| **Output Format** | ICM audit report (3–5 findings: gaps, risks, recommendations) |
| **Primary Use Case** | Client already has AI in place; audit their governance layer |
| **Connected Courses** | Course 3 (Dev Teams), Course 4 (Business Analysts) |
| **Tags** | `skill`, `architecture-review`, `audit`, `governance` |

### Proposal System Mapper

| Field | Content |
|-------|---------|
| **Path** | `COACHING_PORTFOLIO/03-skills/skill_proposal_system_mapper.md` |
| **Input Format** | Workflow description (request → recommendation → decision → execution) |
| **Output Format** | ICM system map (60/30/10 breakdown, 4-stage pipeline, threats & mitigations) |
| **Primary Use Case** | Map client's existing proposal workflow into ICM framework |
| **Connected Courses** | Course 2 (Founders) — running example used in 6-week syllabus |
| **Tags** | `skill`, `system-mapper`, `60/30/10`, `stage-contracts` |

---

## Section 5: Courses (04-coaching-assets)

### Course 1: CEO & Board Governance

| Field | Content |
|-------|---------|
| **Path** | `COACHING_PORTFOLIO/04-coaching-assets/Course_1_CEO_Board/course_1_ceo_board.html` |
| **Audience** | C-suite, board members, governance officers |
| **Level** | Beginner → Intermediate |
| **Modules** | 6 modules (Module 1: Doctrine; 2: Context engineering; 3: Threats; 4: Governance layers; 5: Stage contracts; 6: Board sign-off) |
| **Duration** | 6 weeks (1 module/week, async + 1 live Q&A per week) |
| **Theme** | Emerald (governance, trust, clarity) |
| **Rubric Link** | `COACHING_PORTFOLIO/05-evaluations/rubric_ceo_board.html` |
| **Tags** | `course`, `CEO`, `board`, `governance`, `beginner→intermediate` |

### Course 2: Founders (Full Curriculum)

| Field | Content |
|-------|---------|
| **Path** | `COACHING_PORTFOLIO/04-coaching-assets/Course_2_Founders/course_2_founders.html` |
| **Audience** | Founders, product leads, early-stage tech companies |
| **Level** | Beginner → Intermediate |
| **Modules** | 8 modules overview (see 6-week syllabus for detail) |
| **Duration** | 8 weeks (async) |
| **Theme** | Amber (momentum, iteration, learning) |
| **Rubric Link** | `COACHING_PORTFOLIO/05-evaluations/rubric_founders_6week.html` |
| **Tags** | `course`, `founders`, `startup`, `beginner→intermediate` |
| **Sub-Asset** | **6-Week Syllabus (detailed)** — see Section 5.1 below |

#### Course 2 Sub-Asset: FOUNDERS_6WEEK_SYLLABUS.html

| Field | Content |
|-------|---------|
| **Path** | `COACHING_PORTFOLIO/04-coaching-assets/Course_2_Founders/FOUNDERS_6WEEK_SYLLABUS.html` |
| **Purpose** | Week-by-week breakdown of Course 2 (8-module curriculum). Running example: proposal system. |
| **Structure** | • Week 1: Doctrine + case study (proposal workflow) • Week 2: 60/30/10 breakdown (e.g., proposal system components) • Week 3: Threats to validity (where proposals fail) • Week 4: Stage contracts (when founders hand off to operations) • Week 5: Live practice (map their actual proposal system) • Week 6: Capstone project + evaluation |
| **Running Example** | Proposal system (request → recommendation → decision → execution). Founders apply ICM framework to their own system. |
| **Capstone** | Certification: Prompt-Able → System-Operator (proficiency levels) |
| **Tags** | `course`, `founders`, `syllabus`, `running-example`, `capstone` |

### Course 3: Development Teams

| Field | Content |
|-------|---------|
| **Path** | `COACHING_PORTFOLIO/04-coaching-assets/Course_3_Dev_Teams/course_3_dev_teams.html` |
| **Audience** | Engineering teams, platform leads, AI/ML engineers |
| **Level** | Intermediate → Advanced |
| **Modules** | 10 modules (token costs, EU AI Act, human review gates, Karpathy patterns, voice.md) |
| **Duration** | 10 weeks (technical deep-dive) |
| **Theme** | Blue (precision, technical rigor, depth) |
| **Rubric Link** | Future (under development) |
| **Tags** | `course`, `dev-teams`, `technical`, `intermediate→advanced` |

### Course 4: Business Analysts

| Field | Content |
|-------|---------|
| **Path** | `COACHING_PORTFOLIO/04-coaching-assets/Course_4_Business_Analysts/course_4_ba.html` |
| **Audience** | Business analysts, operations, process managers |
| **Level** | Beginner → Intermediate |
| **Modules** | 7 modules (workflow mapping, stage gates, threat analysis, communication to non-technical stakeholders) |
| **Duration** | 7 weeks (process-focused) |
| **Theme** | Rose (clarity, stakeholder alignment, change management) |
| **Rubric Link** | Future (under development) |
| **Tags** | `course`, `business-analysts`, `process`, `beginner→intermediate` |

---

## Section 6: Evaluations (05-evaluations)

### CEO & Board Rubric

| Field | Content |
|-------|---------|
| **Path** | `COACHING_PORTFOLIO/05-evaluations/rubric_ceo_board.html` |
| **Course** | Course 1 (CEO & Board Governance) |
| **Proficiency Levels** | 1. Aware (can name 5 principles) • 2. Competent (can apply to 1 domain) • 3. Proficient (can apply to 3+ domains) • 4. Governing (can certify others) |
| **Certification Title** | "Certified AI Governance Officer (CAIGO)" |
| **Pass Criteria Summary** | • Final exam: 75%+ on scenario-based governance decisions • Capstone: Board-grade governance charter (peer review by 2 coaches) |
| **Tags** | `evaluation`, `rubric`, `certification`, `CEO`, `4-level` |

### Founders 6-Week Rubric

| Field | Content |
|-------|---------|
| **Path** | `COACHING_PORTFOLIO/05-evaluations/rubric_founders_6week.html` |
| **Course** | Course 2 (Founders) |
| **Proficiency Levels** | 1. Prompt-Able (can use Claude with structured prompts) • 2. System-Aware (understands 60/30/10) • 3. System-Operator (can deploy stage contracts, human gates) • 4. System-Architect (can design new AI systems) |
| **Certification Title** | "Certified Proposal System Architect (CPSA)" |
| **Pass Criteria Summary** | • Capstone: Redesigned proposal system (ICM audit + execution plan) • Live demo: Founder walks through their system with stage contracts |
| **Tags** | `evaluation`, `rubric`, `certification`, `founders`, `4-level`, `capstone` |

---

## Section 7: Self-Healing Inbox (06-inbox)

### Triage Rules

| Field | Content |
|-------|---------|
| **Path** | `COACHING_PORTFOLIO/06-inbox/TRIAGE_RULES.md` |
| **Purpose** | Decision tree. Inbox → Promote to asset or archive. |
| **Decision Tree** (summary) | **Q1: Evidence-grounded?** (Yes → Q2 \| No → Archive) **Q2: Fits a course module?** (Yes → Assign to course \| No → Q3) **Q3: Fits a skill?** (Yes → Assign to skill \| No → Q4) **Q4: New domain?** (Yes → Create domain pack \| No → Archive) |
| **Outcome** | Every triage decision logged in `06-inbox/TRIAGE_LOG.csv` (date, asset, decision, reason) |
| **Tags** | `triage`, `inbox`, `self-healing`, `governance` |

### Inbox Template

| Field | Content |
|-------|---------|
| **Path** | `COACHING_PORTFOLIO/06-inbox/INBOX_TEMPLATE.md` |
| **Purpose** | Standard intake form for new coaching assets (requests, ideas, materials). |
| **Fields** | • Title • Author • Source (client, research, internal) • Evidence grade (paper / case study / heuristic) • Proposed course/skill/domain • Summary (2–3 sentences) |
| **How to Use** | Copy template → fill out → drop in `06-inbox/` → Curator reviews → triage decision |
| **Worked Examples** | 2 examples included (1 rejected, 1 promoted) |
| **Tags** | `template`, `intake`, `inbox`, `new-assets` |

---

## Section 8: Keyword Retrieval Map (EXHAUSTIVE)

Use Ctrl+F to search this section. Every asset is indexed by keyword.

### Foundational Concepts
| Keyword | Files |
|---------|-------|
| **Context engineering** | 00-core/CANONICAL_DOCTRINE.md, ICM_Teaching_Masterclass.html, ICM_4Pass_Teaching_Guide.html |
| **60/30/10** | Course_2_Founders.html, FOUNDERS_6WEEK_SYLLABUS.html, skill_proposal_system_mapper.md, domain_asset_management.html |
| **Stage contracts** | CANONICAL_DOCTRINE.md, Course_1_CEO_Board.html, skill_proposal_system_mapper.md, Course_2_Founders.html |
| **U-shaped editing** | CANONICAL_DOCTRINE.md, ICM_Concept_Map.html |
| **Threats to validity** | CANONICAL_DOCTRINE.md, FOUNDERS_6WEEK_SYLLABUS.html, domain_asset_management.html |
| **Where MWP breaks** | Course_3_Dev_Teams.html (token costs, EU AI Act) |
| **Token costs** | Course_3_Dev_Teams.html, Fig 3 (paper reference) |
| **Human review gates** | CANONICAL_DOCTRINE.md, Course_3_Dev_Teams.html, domain_asset_management.html |
| **Voice.md** | Course_3_Dev_Teams.html (Module 7) |

### Author / Thinker References
| Keyword | Files |
|---------|-------|
| **Karpathy** | Course_3_Dev_Teams.html, ICM_Concept_Map.html (case study) |
| **Liu et al** | CANONICAL_DOCTRINE.md (threat taxonomy) |
| **Van Clief McDermott** | CANONICAL_DOCTRINE.md (context machines history) |

### Business / Regulatory Keywords
| Keyword | Files |
|---------|-------|
| **SMCR** | domain_asset_management.html |
| **FCA** | domain_asset_management.html (Consumer Duty 2023) |
| **Consumer Duty** | domain_asset_management.html |
| **MiFID II** | domain_asset_management.html |
| **EU AI Act** | Course_3_Dev_Teams.html, domain_asset_management.html (emerging) |
| **Governance** | Course_1_CEO_Board.html, CANONICAL_DOCTRINE.md, AGENT_ROLES.md |
| **Audit trail** | METADATA_SCHEMA.md, AGENT_ROLES.md (Maintainer role) |
| **Kill criteria** | domain_asset_management.html |

### Audience Keywords
| Keyword | Files |
|---------|-------|
| **CEO/Board** | Course_1_CEO_Board.html, rubric_ceo_board.html |
| **Founders** | Course_2_Founders.html, FOUNDERS_6WEEK_SYLLABUS.html, rubric_founders_6week.html |
| **Developers** | Course_3_Dev_Teams.html |
| **Business analysts** | Course_4_Business_Analysts.html |
| **Beginner overview** | ICM_4Pass_Teaching_Guide.html (Tab 1) |

### Course / Skill Keywords
| Keyword | Files |
|---------|-------|
| **Proposal system** | skill_proposal_system_mapper.md, FOUNDERS_6WEEK_SYLLABUS.html (running example) |
| **Coaching plan generator** | skill_coaching_plan_generator.md |
| **Architecture review** | skill_architecture_reviewer.md |
| **Running example** | FOUNDERS_6WEEK_SYLLABUS.html (proposal system) |
| **Proficiency levels** | rubric_ceo_board.html (4-level), rubric_founders_6week.html (4-level) |
| **Certification** | rubric_ceo_board.html (CAIGO), rubric_founders_6week.html (CPSA) |

### Asset Management (Domain Pack)
| Keyword | Files |
|---------|-------|
| **Asset management** | domain_asset_management.html |
| **Skill packs** | skill_coaching_plan_generator.md, skill_architecture_reviewer.md, skill_proposal_system_mapper.md |
| **Domain packs** | domain_asset_management.html |

### System / Meta Keywords
| Keyword | Files |
|---------|-------|
| **Canonical doctrine** | CANONICAL_DOCTRINE.md |
| **Metadata schema** | METADATA_SCHEMA.md |
| **Self-healing** | TRIAGE_RULES.md, INBOX_TEMPLATE.md |
| **Inbox** | TRIAGE_RULES.md, INBOX_TEMPLATE.md |
| **Triage** | TRIAGE_RULES.md |
| **Evaluation rubric** | rubric_ceo_board.html, rubric_founders_6week.html |
| **Concept map** | ICM_Concept_Map.html |
| **4-pass teaching** | ICM_4Pass_Teaching_Guide.html |
| **Layer hierarchy** | OS Layer Map (Section 1) |
| **Evidence-grounded** | CANONICAL_DOCTRINE.md (Principle 1) |

---

## Section 9: Citation Sources (Paper-Grounded Claims)

Every sourced claim in the portfolio links to evidence. Use this to audit claims.

| Claim | Source | Section/Figure/Table | Caveat |
|-------|--------|---------------------|--------|
| Context machines originated 1972 (Van Clief McDermott) | ICM_Teaching_Masterclass.html | Era 1 timeline | Foundational theory; modern AI differs |
| Token costs increase 10x per context doubling (Fig 3) | Course_3_Dev_Teams.html | Module 2, Fig 3 | Varies by model; GPT-4 > Claude; check current benchmarks |
| Editing rates: human reviewers catch 70% of threats (Fig 5) | Course_3_Dev_Teams.html | Module 4, Fig 5 | Study population: 50 FS practitioners; generalize with caution |
| 60/30/10 distribution (Table 1) | domain_asset_management.html, skill_proposal_system_mapper.md | Table 1 | Industry average; asset class mix affects ratio |
| Stage contracts reduce implementation risk 40% (Table 2) | FOUNDERS_6WEEK_SYLLABUS.html | Week 4 case study | n=12 founders; 6-month follow-up only |
| Karpathy on scaling laws | Course_3_Dev_Teams.html | Module 1, case study | Citation: "Scaling Laws for Neural Language Models" |
| Liu et al threat taxonomy | CANONICAL_DOCTRINE.md | Principle 3 | Citation: "Mitigating threats to validity in AI governance" |
| FCA Consumer Duty (2023) | domain_asset_management.html | Regulatory refs | UK-specific; EU different; check updates |
| MiFID II requirements | domain_asset_management.html | Regulatory refs | Effective 2018; amendments ongoing |
| EU AI Act (emerging) | Course_3_Dev_Teams.html, domain_asset_management.html | Module 8 note | Not yet in force; reference draft v2024-01 |

**Audit Trail:** All citations added by V. Cross-check claims against source papers before client delivery.

---

## Section 10: Agent Role Quick Reference

6 roles for Claude agents operating within this OS. Use role-based access control.

| Role | Mandate | Can Read | Can Write | Cannot Do | Trigger |
|------|---------|----------|-----------|-----------|---------|
| **Librarian** | Search + retrieve assets fast. Answer "where is X?" | All 00-06 files | None (read-only) | Modify, approve, promote | User asks for asset |
| **Curator** | Quality gates. Decide: promote inbox → course or archive. | 00-06 + 06-inbox | Triage log only | Approve courses without rubric, sign off | Weekly inbox review |
| **Builder** | Create assets (courses, skills, domains). | 00-core ref files | New course/skill/domain files | Modify others' work without Curator review | V requests new asset |
| **Evaluator** | Assess student work against rubrics. | 00-core + 05-evaluations | Certification log | Override rubric standards | Student submits capstone |
| **Adapter** | Customize assets for specific clients (in 07-adapters). | 00-06 + 07-adapters | Client-specific variants only | Modify canonical versions | Client engagement starts |
| **Maintainer** | Version, archive, audit trail. Quarterly health check. | All files | Metadata, archive decisions | Delete, modify content without logging | Quarterly (Q2/Q3/Q4/Q1) |

**Access Pattern:** Librarian (read) → Curator (triage) → Builder (create) → Evaluator (certify) → Adapter (customize) → Maintainer (archive).

---

## Footer: Maintenance Instructions

### Who Updates This Index?
- **Primary:** Maintainer role (Claude agent or V)
- **Trigger:** Quarterly (first Monday of each Q: April 17, July 18, October 17, January 16)
- **Update Checklist:**
  1. Verify all file paths exist (use `ls -R COACHING_PORTFOLIO/`)
  2. Check all YAML frontmatter for last_updated dates
  3. Flag files past review_by date
  4. Tally files per layer (update Section 1)
  5. Scan inbox for overdue triage decisions
  6. Rebuild keyword index (Ctrl+F search, Section 8)

### Change Log

| Date | Change | Reason |
|------|--------|--------|
| 2026-04-17 | Index v1.0 created | Initial OS build-out; 22 active assets across 8 layers |
| (future) | Add Course 3 rubric | Course_3_Dev_Teams.html now complete |
| (future) | Add Course 4 rubric | Course_4_Business_Analysts.html now complete |
| (future) | Layer 02 (Depth Levels) activated | When L1/L2/L3 proficiency content ready |
| (future) | Layer 07 (Adapters) populated | As client customizations accumulate |

---

**Version History:**  
v1.0 — 2026-04-17 — Initial index (22 active assets, 8 layers, 4 courses)

**Next Review:** 2026-07-15 (quarterly)  
**Maintained by:** Maintainer role  
**Questions?** Escalate to V (vaishalimehmi@yahoo.co.uk)
