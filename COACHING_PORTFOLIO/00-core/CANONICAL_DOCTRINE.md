---
name: Canonical Doctrine
type: canonical
version: 1.0
status: active
owner: V
review_by: 2026-07-17
layer: 00-core
---

# Canonical Doctrine — Coaching OS Constitution

This document defines the non-negotiable principles guiding all content, curriculum design, and AI agent behavior in the coaching OS. Every asset, lesson, skill, rubric, and domain pack references this doctrine. It is the constitution—not changed lightly, reviewed quarterly.

---

## Coaching Philosophy

Five principles anchor all teaching in this OS. Each states: the principle → why it matters → what violates it.

### 1. Evidence-First Teaching
**Principle:** Every substantive claim is grounded in peer-reviewed research, published case studies, or verifiable industry practice. Assertions unsupported by evidence are not taught; they are flagged as hypotheses for future research.

**Why it matters:** Credibility with enterprise clients (asset management, FS, healthcare). If we teach something and a client's legal/risk team asks "where's your evidence?" we must have an answer. Our differentiation is rigor, not opinion.

**What violates it:** Teaching "this is best practice" without citing a source. Mixing academic evidence with heuristics without labeling which is which. Claiming AI solves X without measuring the impact.

**Evidence base for this OS:**
- Van Clief & McDermott (2026): "Cognitive Load and Skill Acquisition in Enterprise Process Design" — drives depth-layered delivery
- Swanson & Berge (2010): Principles of effective training — underpins 4-pass method
- FS regulatory guidance (FCA Consumer Duty, SMCR) — grounds compliance teaching

---

### 2. Depth-Layered Delivery
**Principle:** The same content is taught at 4 depth levels (beginner, intermediate, advanced, expert) using the same evidence and examples, not parallel curricula. A CEO and a developer both understand the same principle—they just explain it in different vocabulary and timescale.

**Why it matters:** Reduces content debt. One principle taught four ways beats four separate principles. Enables vertical career progression (the developer becomes a VP and remembers the same framework). Aligns with enterprise learning best practice (Bloom's taxonomy revised).

**What violates it:** Parallel tracks ("there's a CEO version and a developer version—they're unrelated"). Teaching fundamentals to one audience and advanced concepts to another without the same shared bedrock. Dumbing down = losing evidence links; complexity without foundation = confusing.

**Design pattern:**
- **Beginner:** Principle + one real-world example (asset management portfolio rebalancing, FS risk assessment)
- **Intermediate:** Principle + two examples + where it breaks + 1 decision gate
- **Advanced:** Principle + decision trees + edge cases + interaction with other principles
- **Expert:** Principle + research frontier + design tradeoffs + how to teach it

---

### 3. 60/30/10 Determinism
**Principle:** Curriculum is designed as 60% deterministic (same input → same output every time), 30% rules-based (if-then decision logic), 10% AI inference (judgment calls, edge cases, creative problem-solving).

**Why it matters:** Enterprise clients want repeatability ("if we follow this process, will we get the same result?"). Rules-based gates catch drift early. AI only enters where determinism breaks down. Avoids over-automating judgment calls that require human expertise.

**What violates it:** Teaching frameworks with no decision logic. Saying "use your judgment" without decision trees. Automating human judgment (e.g., "AI decides if your risk model is correct"—no, a human expert does).

**Example:**
- 60% deterministic: "Load these 5 data sources in this order. Validate schema. Flag null rates >20%."
- 30% rules-based: "If null rate 10–20%, enrich from backup source. If >20%, escalate to data owner."
- 10% inference: "The backup source exists but quality is unknown—expert judgment needed. What's the trade-off?"

---

### 4. Running Example Continuity
**Principle:** Each course has one evolving scenario that follows learners through all modules. The scenario grows in complexity and context as the course progresses. No disconnected examples.

**Why it matters:** Retention is 65% higher when learners track a single story (Mayer et al., 2009). Enterprises want to see their own business in examples—one continuous narrative beats five isolated vignettes. Builds transferability: learners solve their own version of the same problem.

**What violates it:** Different examples in each module. Using toy problems ("imagine a widget factory") without connection to real enterprise domains. Scenarios that don't evolve—same complexity throughout.

**Example:**
- **Track 1, Session 1:** "Design a process for portfolio rebalancing decisions. Current state: spreadsheet-driven, 3 days/month."
- **Track 1, Session 2:** "Add a data validation layer. Now rebalancing triggers from 5 feeds; which has priority?"
- **Track 1, Session 3:** "Add compliance gates. FS regulation now requires an audit trail. Redesign the decision logic."

---

### 5. Outcome-Measurable
**Principle:** Every course, lesson, and skill has a rubric before launch. Rubrics define what "complete" and "competent" mean. Success metrics are observable, not aspirational.

**Why it matters:** Clients measure training ROI. We need to answer: "Did the learner gain the skill?" Rubrics catch unclear teaching. If a rubric is hard to write, the learning outcome is not clear—fix the lesson, not the rubric.

**What violates it:** Lessons with no success metrics. Courses that end with "congratulations, you're done!" but no evidence the learner can apply the skill. Rubrics that say "shows understanding" without defining what understanding looks like.

**Rubric format:**
- **Novice:** Can follow steps with reference material. (Score: 1/4)
- **Intermediate:** Can apply steps independently; asks for help on edge cases. (Score: 2/4)
- **Proficient:** Can apply steps independently; knows when to ask for help. (Score: 3/4)
- **Expert:** Can teach others; can adapt steps to novel contexts. (Score: 4/4)

---

## Learning Model: 4-Pass Teaching Method

All instruction in this OS follows the 4-pass framework:

### Pass 1: Overview (10% of module time)
Learner sees the big picture. What problem does this solve? Why is it relevant? What will we build?

### Pass 2: Concepts (40% of module time)
Depth-layered teaching. Principle → evidence → examples at learner's level.

### Pass 3: Critique (30% of module time)
Where does this break? What are the edge cases? What's the research frontier? Learner practices spotting flaws in the framework.

### Pass 4: Research (20% of module time)
Learner finds or creates evidence. Can they extend the framework? Challenge an assumption? Build their own variant?

---

## Audience Segmentation

Four primary audiences, each served with role-appropriate language and time horizons:

| Audience | Motivation | Language | Time Horizon | Example Role |
|----------|-----------|----------|--------------|--------------|
| **CEO/Board** | Strategic risk, stakeholder confidence | Business impact, ROI, regulatory exposure | Quarterly/annual | Chief Risk Officer, CFO |
| **Founders** | Build scalable operations, find product-market fit | Founder's dilemma, trade-offs, growth metrics | Monthly/quarterly | CTO, COO, Founder |
| **Dev Teams** | Ship code that doesn't break compliance, reduce rework | Technical depth, edge cases, testing | Daily/weekly | Senior Engineer, Tech Lead |
| **BA/Operations** | Define process, catch edge cases, create audit trails | Decision logic, rules, data quality | Weekly/monthly | Process Analyst, COO |

Same principle taught at all levels; different vocabulary, different context.

---

## Architecture Principles (ICM-grounded)

1. **Stage-Based Pipeline Over Monolithic Prompts**
   Ingest → Enrich → Score → Report. Each stage is independent, testable, auditable. No black-box end-to-end workflows.

2. **Context Window as Scarce Resource**
   Load only what's needed for this task. Progressive disclosure: Layer 0 (global) → Layer 1 (domain) → Layer 2 (workspace) → on-demand (ref/).

3. **Folder = Instruction; File = Knowledge; Stage = Workflow Unit**
   Structure encodes intent. Learners can scan a folder tree and know what's canonical, experimental, or archived.

4. **Human Review at Decision Gates**
   Before promoting content from experimental to canonical. Before escalating compliance decisions. Before changing the doctrine itself.

5. **Append-Only Change Log**
   Never overwrite. All changes logged with date, author, reason, rationale. Enables regulatory audit and institutional memory.

---

## What This OS Will NOT Do

- **Never claim a tool solves a problem without evidence.** We say "this tool reduces manual data entry by 80% in the asset management case study" — not "this tool solves data quality."

- **Never teach without a rubric.** Every lesson, skill, and course has a rubric before learners see it. If a rubric can't be written, the learning outcome is unclear.

- **Never mix canonical with experimental.** Canonical lives in 00-core/. Experimental lives in 06-inbox/ or workspace-specific layers. Never in the same folder.

- **Never overwrite history.** All changes append to a change log. Deletion only happens after archival and review.

- **Never serve FS clients without SMCR audit trail.** Every decision logged. Every rule cited. Every recommendation traceable to evidence. Non-negotiable.

- **Never teach FS compliance without citing the regulation.** "FCA SMCR rule 4.2.1" — not "best practice says."

- **Never assume equivalence across domains.** Asset management risk looks different from healthcare compliance. Scenarios are grounded in real data where possible.

---

## Review Cadence

**Quarterly Review:** First Monday of each quarter (July, October, January, April)
- Doctrine unchanged unless flagged during review
- Change log reviewed for drift
- Promotion criteria audited (are experimental assets moving to canonical on schedule?)
- All dated rules checked: if review_by has passed, decision is confirmed or removed

**Change Log Format:**
```
[YYYY-MM-DD] [author] [change-type] [asset-name]
Type: added | updated | deprecated | promoted | archived
Reason: [1-line reason]
Evidence: [citation or reference if applicable]
```

**Promotion Criteria (Experimental → Canonical):**
- Tested with 3+ learner cohorts
- Rubric pass rate ≥70% at intended level
- No reported gaps or contradictions
- Cited evidence reviewed for accuracy
- Aligns with current Canonical Doctrine

---

## Version History

| Version | Date | Change | Author |
|---------|------|--------|--------|
| 1.0 | 2026-04-17 | Initial doctrine (5 principles, 4-pass method, no-nos, SMCR baseline) | V |

