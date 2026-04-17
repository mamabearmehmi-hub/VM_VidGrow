---
name: Depth-Layered Progression Model
type: template
version: 1.0.0
status: canonical
audience: [All]
industry: [all]
level: [beginner, intermediate, advanced, expert]
provenance: Canonical Doctrine (Section 2), Van Clief & McDermott (2026)
prerequisites: [CANONICAL_DOCTRINE.md]
success_metrics: "Coach can map any course module across 4 depth levels; client can identify their entry point; learner progresses with clear gates"
tags: [curriculum-design, depth-progression, governance, learning-outcomes]
owner: V
created: 2026-04-17
updated: 2026-04-17
review_by: 2026-07-17
---

# Depth-Layered Progression Model

This template defines how any course module scales across 4 depth levels. Same content, different pace, vocabulary, and evidence depth. Enables one piece of content to serve CEOs and developers simultaneously.

---

## The Four Depth Levels

### Level 1: Orientation
**Learning Objective:** Learner can articulate WHY this principle matters and see it in their domain.

**Content Volume:**
- 1 introductory session (30–45 min)
- 1 running example scenario (their industry)
- 1 decision point (binary choice: proceed or escalate?)

**Assessment Type:**
- Recognition quiz (5–7 items: "which statement correctly describes this principle?")
- Scenario identification ("which situation calls for this principle?")
- No hands-on task required

**Prerequisite Gates:**
- None for entry (true beginner level)
- Learner must pass recognition quiz at ≥70% before advancing

**Time Investment:** 1–2 hours total (self-paced; 1 live session optional)

**Audience Fit:**
- CEOs/Board: Strategic overview only
- New joiners: Getting oriented to process design philosophy
- Non-technical stakeholders: Need context without implementation details

---

### Level 2: Foundation
**Learning Objective:** Learner can APPLY this principle with reference materials and expert review.

**Content Volume:**
- 2–3 interactive sessions (45 min each)
- 3 worked examples (scaffolded: simple → moderate → complex)
- 1 real process from their domain (anonymized or client-provided)
- 2 decision gates (where does this principle apply vs. break down?)
- Rubric: proficient = "apply with reference, ask for help on edge cases"

**Assessment Type:**
- Applied task: "Design a 2-stage decision tree for [their process]. Must label each gate and cite the principle."
- Code review or document review by expert (real-time feedback)
- Rubric scoring (1–4 scale)

**Prerequisite Gates:**
- Must pass Level 1 orientation (recognition ≥70%)
- Must have 2+ years in role (or equivalent domain context)
- Must commit to 6 hours of engagement (4 sessions + homework)

**Time Investment:** 6–8 hours (2 weeks at 3–4 hrs/week)

**Audience Fit:**
- Founders: Need to build scalable operations
- BAs/Operations: Define processes, catch edge cases
- Junior developers: Learn the framework before coding
- Entry-level managers: Understand why certain gates exist

---

### Level 3: Practice
**Learning Objective:** Learner can APPLY this principle independently; knows when to escalate; can identify edge cases before they break the system.

**Content Volume:**
- 4–6 workshops (60 min each, cohort-based)
- 5+ worked examples (diverse industries, edge cases highlighted)
- 2 real case studies (pre/post analysis: "what was wrong, what did we fix?")
- 3–4 decision trees (from canonical library) deconstructed: "where would this principle break?"
- Research reading: 1 peer-reviewed paper or FS regulatory citation
- Rubric: proficient = "apply independently; know when to escalate"

**Assessment Type:**
- Capstone project: "Take a broken process from your domain. Apply 3 principles to redesign it. Document your reasoning."
- Peer review (code-review style)
- Rubric scoring (1–4 scale); must score ≥3/4 to advance

**Prerequisite Gates:**
- Must pass Level 2 Foundation at Proficient (3/4) or better
- Must demonstrate 2+ independent applications (homework)
- Must attend ≥80% of live sessions
- FS clients: Must pass SMCR scenario test (simulated decision with audit trail)

**Time Investment:** 12–16 hours (4–6 weeks at 3–4 hrs/week, cohort-paced)

**Audience Fit:**
- Dev teams: Ship code that doesn't break compliance
- Senior BAs: Design systems with audit trails
- FS risk officers: Make decisions documented for FCA inspection
- Product managers: Own end-to-end process design

---

### Level 4: Mastery
**Learning Objective:** Learner can TEACH this principle; design novel applications; challenge the framework; contribute to next-generation evidence base.

**Content Volume:**
- 2–3 research deep-dives (frontier topics; what does research not yet answer?)
- Deconstruction of failure cases: "This principle failed in [case]. Why? What would have prevented it?"
- Design trade-offs: "This principle optimizes for X. What trade-off are we making on Y?"
- Learner extends framework: "Design a variant for [new domain]"
- Literature synthesis: Learner compiles 3+ sources on principle evolution
- Rubric: expert = "teach others; adapt to novel contexts; spot gaps in framework"

**Assessment Type:**
- Design a teaching scenario: "Create a Level 2 lesson for [new audience]. Write learning objectives, examples, rubric."
- Research proposal: "What's one question this principle doesn't answer? Design a study to explore it."
- Peer teaching (co-facilitation of Level 2/3 cohort)
- Publication readiness: Can this person author a case study for the library?

**Prerequisite Gates:**
- Must pass Level 3 Practice at Expert (4/4)
- Must demonstrate ability to teach (co-facilitate 1 live session minimum)
- Must produce 1 artifact suitable for promotion to canonical (case study or adapted framework)
- FS clients: Must author SMCR-compliant scenario and audit trail (reviewed by V)

**Time Investment:** 20+ hours (ongoing; typically 3–6 month engagement)

**Audience Fit:**
- FS heads of compliance: Set firm-wide standards
- Architects: Design systems across portfolios
- Coaches/mentors: Build next generation of practitioners
- Product teams: Evolve platform to reflect latest evidence

---

## Content Progression: Example Topic — Prompt Engineering

Below is how one topic (Prompt Engineering) gets taught at all 4 levels using the same principle but scaled depth.

### Level 1: Orientation — Prompt Engineering

**Objective:** Understand why structured prompts matter.

**Content (1 session):**
- Video (10 min): "Why your AI prompts fail (and how to fix them)" — narrative: unclear input → vague output → rework. Clear input → predictable output → confidence in AI.
- Running Example: "You're writing an email to a client. You tell an assistant 'write something nice.' They write a love letter. You tell them 'write a professional email summarizing Q1 results with 3 bullets.' They deliver exactly what you need. The difference: constraint clarity."
- Decision Gate: "Should I use AI for [this task] or handle it manually?" (Binary: does task require creativity or precision? If precision → use AI with structured prompt. If pure creativity → maybe not.)

**Assessment:**
- Quiz (5 items): "Which prompt is more likely to give reliable output? A) 'Write something about risk.' B) 'Write a 200-word summary of portfolio concentration risk, define concentration, cite 1 example.'"
- Scenario: "Your firm needs a daily risk report. Would you use a structured prompt or manual process?"

**Time:** 1 hour

---

### Level 2: Foundation — Prompt Engineering

**Objective:** Write basic structured prompts; get consistent output; understand failure modes.

**Content (3 sessions):**

**Session 1 — Prompt Structure (45 min):**
- Live walkthrough: Anatomy of a working prompt (PERSONA + TASK + CONSTRAINTS + EXAMPLES)
- Worked Example 1 (Simple): "Write a compliance checklist" → shows weak prompt vs. strong prompt
- Worked Example 2 (Moderate): "Classify fund transactions as Type A or Type B" → shows how examples prevent misclassification
- Scaffold: Learner writes 2 prompts from template; gets feedback

**Session 2 — Decision Gates (45 min):**
- When does a structured prompt break? (Edge cases: contradictory constraints, ambiguous classification)
- Worked Example 3: "We asked the AI to rank funds by risk. It used volatility, but we meant concentration. We should have been explicit."
- Gate 1: "Does this task have a clear right answer?" If no → needs human review.
- Gate 2: "Does the AI need to make judgment calls?" If yes → escalate to expert.

**Session 3 — Applied Practice (45 min):**
- Cohort workshop: Write a prompt to [process their own workflow]
- Peer review template (5 questions: Is PERSONA clear? Are CONSTRAINTS testable? Do EXAMPLES cover edge cases? etc.)

**Real Process (Anonymized):**
- Case: Portfolio manager needs daily NAV report from raw data feed. Old way: 3 hours manual. With structured prompt to AI: 20 minutes validation + machine generation = 4 hours total (human still owns decision).

**Assessment:**
- Task: "Write a structured prompt to classify [their] transactions. Document what you're optimizing for. Test with 3 examples."
- Rubric: Can they articulate why their prompt will be reliable? Do constraints map to real business rules?

**Prerequisite:** Pass Level 1 recognition quiz (≥70%)

**Time:** 6–8 hours (3 sessions + 2–3 hrs homework)

---

### Level 3: Practice — Prompt Engineering

**Objective:** Design prompts that handle edge cases; know when to redesign vs. escalate.

**Content (4–6 workshops):**

**Workshops 1–2: Edge Case Design**
- Deconstruction: Real failures ("We asked the AI to summarize 10 funds. It made up a fund.")
- Root cause: Prompt didn't say "Only use funds in this list." AI hallucinated.
- Fix: Add explicit constraint + validation gate ("Verify output fund list against source.")
- Worked Examples: 3 failure scenarios, diagnosis + fix

**Workshops 3–4: Multi-Stage Prompts**
- Most business processes need 2+ AI calls (ingest → enrich → score → report)
- Each stage has different constraints
- Case study: Real NAV reporting process (4 stages, 5 decision gates, audit trail requirements)
- Learner designs 2-stage prompt sequence for their process

**Workshops 5–6: SMCR & Audit (FS only)**
- FS regulatory requirement: Every AI recommendation logged (who, what, when, why)
- Prompt design must support audit trail (model name, input hash, output, timestamp)
- Case: "We gave an AI prompt that outputs 'Risk Level: High.' But we never logged which model, which version, which inputs. FCA came asking. We couldn't explain the decision."
- Learner designs audit-trail-compatible prompt (includes logging directives)

**Real Case Studies:**
- Pre: Manual asset classification, 5 days/week, error rate 12%
- Post: Structured prompt (3-stage), 6 hours/week, error rate 1%
- Post-post: Added SMCR audit trail (added 1 hour/week overhead) — FCA compliant, defensible

**Research Reading:**
- 1 paper: e.g., "Prompt Engineering Best Practices" (Isa Fulton, 2025) or similar
- FS regulatory guidance: FCA SMCR audit trail requirements

**Assessment:**
- Capstone: "Redesign your firm's [process] using structured prompts. Document: current state → proposed design → trade-offs (speed vs. accuracy vs. audit burden). Implement 2-stage prompt. Test with real data. Record results (error rate, time, audit trail)."
- Rubric (1–4 scale):
  - 1 = Prompt written; doesn't handle edge cases
  - 2 = Prompt handles main cases; 1–2 edge cases identified but unresolved
  - 3 = Prompt handles main cases + edge cases; decision gates clear; audit trail present
  - 4 = Above + can articulate trade-offs; knows when to redesign vs. escalate; ready to teach

**Prerequisite:** Level 2 proficient + pass code review

**Time:** 12–16 hours (4–6 weeks cohort-paced)

---

### Level 4: Mastery — Prompt Engineering

**Objective:** Contribute to next-generation prompt design; teach the field; redesign the framework itself.

**Content:**

**Research Deep-Dive:**
- Question: "Current prompt engineering is trial-and-error. Can we make it deterministic?"
- Literature synthesis: Compile 5+ sources (Jailbreaking, instruction tuning, in-context learning, etc.)
- Gap analysis: "What does research NOT answer?"

**Failure Case Deconstruction:**
- Take a high-stakes failure (e.g., "AI gave wrong risk rating; client lost £10M")
- Root cause: Prompt didn't constrain hallucination path
- Research question: "How would we design a prompt that makes hallucination impossible?"
- Design variant: Propose new prompt architecture

**Design Trade-Offs:**
- Current framework optimizes for: Speed (minimize tokens) + Clarity (minimize ambiguity)
- Trade-off being made: Audit overhead (logging increases latency)
- Research: Can we log asynchronously? What's the compliance cost?

**Learner Extends Framework:**
- Domain: [New domain, e.g., healthcare, legal]
- Task: "Design a prompt framework for [healthcare clinical note summarization] that meets [regulatory constraint]"
- Output: Complete framework (personas, constraints, examples, audit trail, rubric)

**Assessment:**
- Co-teach: Learner facilitates 1 Level 2/3 session (full design, live delivery, learner feedback)
- Research proposal: "What's a question prompt engineering can't answer? Design a study to explore it."
- Artifact: Produce a case study suitable for promotion to canonical library
  - For FS clients: "How Schroders Designed Deterministic Prompts for NAV Reporting" (SMCR-auditable design)

**Prerequisite:** Level 3 expert (4/4) + demonstrated teaching ability

**Time:** 20+ hours over 3–6 months (ongoing mentorship)

---

## Audience-to-Entry-Point Mapping

Route learners to the right level based on role + context:

| Audience | Domain Context | Entry Point | Progression | Notes |
|----------|---|---|---|---|
| **CEO/Board** | Any | Level 1 (Orientation) | Optional → Level 2 (Foundation) | Skip Level 3/4. Focus: strategic impact ("AI reduces manual effort 60%"), regulatory risk ("every recommendation auditable") |
| **Founders** | Building ops | Level 1 → **Level 2** → Level 3 → (Level 4 optional) | Full progression. Must reach Level 3. Time: 3–4 months |
| **Dev Teams** | Coding + deployment | **Level 2** → Level 3 → (Level 4 optional) | Skip Level 1 (too basic). Must reach Level 3 (ship production code). Can skip to Level 4 with evidence of mastery |
| **BAs/Operations** | Process design | Level 1 → **Level 2** → **Level 3** → (Level 4 optional) | Typical: stop at Level 3 (design + audit). Level 4 only if teaching peers |
| **FS Compliance** | Regulatory | Level 1 → Level 2 → **Level 3 (SMCR track)** | SMCR audit trail mandatory at Level 3. V signs off. |
| **FS Risk** | Decision-making | Level 1 → Level 2 → **Level 3 (evidence + audit)** | Same as Compliance. Level 4 = author regulatory guidance |

---

## Prerequisite Gates (What Must Be True Before Advancing)

### Gate 1: Level 1 → Level 2
- [ ] Recognition quiz ≥70% (5 of 7 items correct)
- [ ] Learner articulates ONE scenario where principle applies in their domain
- [ ] Learner commits to Level 2 time investment (6–8 hours over 2 weeks)

### Gate 2: Level 2 → Level 3
- [ ] Applied task passed: wrote structured prompt/process; got expert review feedback
- [ ] Rubric score ≥3/4 (Proficient)
- [ ] Attended ≥80% of live sessions (or completed async equivalents with tutor review)
- [ ] For FS: SMCR scenario test passed (decision + audit trail defensible)

### Gate 3: Level 3 → Level 4
- [ ] Capstone project scored 4/4 (Expert)
- [ ] Demonstrated ability to teach (co-facilitated 1 live session minimum OR created teaching artifact)
- [ ] Produced 1 artifact ready for canonical promotion (case study or extended framework)
- [ ] For FS: Authored SMCR scenario + audit trail; reviewed by V

---

## Self-Healing: How This Model Gets Updated

When teaching evidence contradicts the model:

1. **Coach encounters a gap** (e.g., "Level 2 learners struggle with edge cases; need more scaffolding")
2. **Coach logs the issue** in a file `COACHING_PORTFOLIO/issues/[date]-[topic].md` with evidence (learner names, passage rate, quote from feedback)
3. **Curator reviews quarterly** (Q2/Q3/Q4/Q1) — flags if pattern appears 3+ times
4. **Doctrine update proposal** → if valid, update DEPTH_MODEL.md with new example, adjusted time estimate, or new gate
5. **Change log entry** (appended to this file, immutable)

### Change Log

| Date | Author | Change | Evidence | Status |
|------|--------|--------|----------|--------|
| 2026-04-17 | V | Initial DEPTH_MODEL (4 levels, example: Prompt Engineering, audience routing, gates) | Created / Canonical Doctrine | canonical |

---

## Files in This Model

- **This file:** DEPTH_MODEL.md (governance template)
- **Referenced:** CANONICAL_DOCTRINE.md (principles), METADATA_SCHEMA.md (YAML format)
- **Created during design:** 
  - Level-specific rubrics (1–4 scales)
  - Example lesson plans (for each level, each module)
  - Assessment templates (quiz, applied task, capstone)
