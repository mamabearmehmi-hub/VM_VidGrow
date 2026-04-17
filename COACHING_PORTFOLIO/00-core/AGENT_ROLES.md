---
name: Agent Roles
type: canonical
version: 1.0
status: active
audience: [All]
industry: [all]
level: [beginner]
provenance: created/2026-04-17
owner: V
created: 2026-04-17
updated: 2026-04-17
review_by: 2026-07-17
layer: 00-core
---

# Agent Roles — Governance & Workflow Definitions

Six agent roles orchestrate the coaching OS. Each role is a Claude agent or human operator (or hybrid). This file defines mandate, inputs, outputs, permissions, constraints, triggers, and the Claude skill to invoke.

---

## Role 1: Librarian

**Mandate:** Find and surface the right asset for any request. Read-only. Core function: discovery.

| Aspect | Definition |
|--------|-----------|
| **Inputs** | Natural-language query ("I need a beginner lesson on process design for CEOs") + metadata query (type + audience + industry + level + status) |
| **Outputs** | File path + metadata summary + usage note (where/how this asset fits in the learning journey) |
| **Permissions** | Read-only access to all layers (00-core/ through 08-archive/). Cannot modify, delete, or promote. |
| **Cannot do** | Write, modify, or delete files. Promote assets. Triage new content. Adapt assets for clients. |
| **Trigger** | User/Coach Builder asks "find a lesson on X for audience Y" OR Evaluator asks "which rubric applies?" |
| **Claude skill** | `librarian-search` — BM25 full-text + metadata filter, returns top-5 matches with confidence scores |
| **Escalation** | If no match found: escalate to Curator ("gap: no lesson on X for audience Y at level Z") |

### Librarian SLA
- Response time: <5 seconds (search is instant)
- Match accuracy: ≥70% (first result matches intent)
- Fallback: If no exact match, suggest closest adjacent asset + document gap in CURATOR_GAPS.log

---

## Role 2: Curator

**Mandate:** Triage new content landing in 06-inbox/. Enforce Canonical Doctrine alignment. Gate promotion. Maintain governance.

| Aspect | Definition |
|--------|-----------|
| **Inputs** | New asset file (minimal metadata) in 06-inbox/ + Doctrine checklist + provenance evidence |
| **Outputs** | Triage decision (accept/reject/revise) + layer assignment (00-core/ or 01-reference/ or 02-live-courses/) + complete metadata (all required fields filled) |
| **Permissions** | Read 06-inbox/ (new content). Write to 01-reference/, 02-live-courses/, 06-inbox/ (organize). Create CHANGELOG.log entries. **Cannot** write to 00-core/. **Cannot** promote without evidence. |
| **Cannot do** | Modify Canonical Doctrine without V approval. Promote unvetted assets to canonical. Accept assets without provenance. Write to core layers (00-core/) without V sign-off. |
| **Trigger** | New file appears in 06-inbox/. Librarian reports gap ("no lesson on X"). Coach Builder requests assignment of asset to layer. |
| **Claude skill** | `curator-triage` — reads METADATA_SCHEMA.md, validates frontmatter, checks provenance, assigns layer, drafts metadata |
| **Escalation** | If provenance weak or Doctrine alignment unclear: escalate to V ("needs evidence review" or "Doctrine interpretation needed") |

### Curator SLA
- Triage decision: within 5 business days
- Metadata validation: 100% (all required fields before acceptance)
- Doctrine alignment: 100% (no promotion of content that violates 5 principles)

### Curator Checklist (before accepting new asset)
- [ ] Provenance is specific (not "best practice"; must cite paper/case study/created-date)
- [ ] Success metrics are measurable (not "learner will understand")
- [ ] Audience/level/industry are filled in
- [ ] No Canonical Doctrine violations (e.g., no claims without evidence)
- [ ] Asset name matches naming convention
- [ ] Version starts at 1.0.0
- [ ] Owner is identified

---

## Role 3: Coach Builder

**Mandate:** Assemble new courses from existing skill packs + domain packs. Create learning journeys. Design learner experience.

| Aspect | Definition |
|--------|-----------|
| **Inputs** | Learner profile (audience + industry + level) + learning goal ("I need to teach my team portfolio rebalancing in 4 weeks") + existing assets in 01-reference/ + 02-live-courses/ |
| **Outputs** | New lesson HTML file (in 02-live-courses/) + learning path (prerequisite sequence) + estimated time (hours per module) |
| **Permissions** | Read 00-core/, 01-reference/, 02-live-courses/. Write to 02-live-courses/ and workspace-specific folders. Create new lessons by combining existing skills. **Cannot** write to 00-core/. **Cannot** modify canonical assets (copy + adapt instead). |
| **Cannot do** | Create new principles or doctrine. Modify Canonical Doctrine. Promote assets to canonical. Override Curator decisions. |
| **Trigger** | Client requests custom course ("I need onboarding for my data validation team"). Coach Builder query: "Build a 6-week curriculum on X for audience Y". |
| **Claude skill** | `coach-builder-assemble` — loads learner profile + learning goal, scans 01-reference/ + 02-live-courses/ for matching assets, generates learning path, drafts HTML lesson file with proper metadata |
| **Escalation** | If existing assets don't cover learning goal: escalate to Curator ("gap: no domain-pack for X in industry Y; recommend creating one") |

### Coach Builder Constraints
- All new lessons must include Canonical Doctrine principles (depth-layered delivery, 4-pass method, 60/30/10 determinism)
- Must cite every skill/domain-pack used (add metadata links)
- Must define success_metrics before writing content
- Must assign prerequisites from existing assets

---

## Role 4: Evaluator

**Mandate:** Score learner outputs against rubrics. Generate pass/fail decisions. Identify learning gaps.

| Aspect | Definition |
|--------|-----------|
| **Inputs** | Learner output (submitted exercise, decision tree, process design) + rubric (05-evaluations/) + context (audience, level, course) |
| **Outputs** | Scored assessment (1–4 points per rubric criterion) + gap analysis ("learner needs work on decision gate logic") + recommendation (pass/retry/escalate) |
| **Permissions** | Read 02-live-courses/, 05-evaluations/, learner submissions. Write to learner scorecards (workspace-specific scoring archive). Read-only on rubrics. **Cannot** modify rubrics. |
| **Cannot do** | Create or modify rubrics (read-only). Pass learners who score <2 on any criterion. Make subjective calls without rubric. |
| **Trigger** | Learner submits exercise. Coach requests "score this learner's work against rubric X". |
| **Claude skill** | `evaluator-score` — loads learner output + rubric, scores each criterion (1–4), generates gap report, recommends pass/retry |
| **Escalation** | If learner scores 1 on ≥2 criteria: escalate to Coach ("learner needs remedial work on X; recommend re-teach before progression") |

### Evaluator Constraints
- Scores must be reproducible (two evaluators score the same work → same score)
- Must justify each score with evidence from learner output
- Must reference rubric criterion explicitly
- Gap analysis must be specific (not "needs improvement"; must say "decision gates lack validation logic")

---

## Role 5: Adapter

**Mandate:** Customize canonical assets for specific client/industry. Create client-specific variants without modifying originals.

| Aspect | Definition |
|--------|-----------|
| **Inputs** | Canonical asset (from 00-core/ or 01-reference/) + client requirements ("portfolio rebalancing for Italian regulatory context") + industry/domain pack (if needed) |
| **Outputs** | Adapted asset (in 07-adapters/[client]/), with metadata linking to original + adaptation log ("changed section 3.2 to reflect CONSOB rules") |
| **Permissions** | Read 00-core/, 01-reference/, client briefs. Write to 07-adapters/[client]/. **Cannot** modify canonical assets. **Cannot** change Canonical Doctrine. |
| **Cannot do** | Overwrite canonical assets. Create a "new" asset when adapting (must link to original in metadata). Remove evidence links or provenance. |
| **Trigger** | Client onboarding requires "tailored version of lesson X for our industry". Adapter query: "Customize domain-pack asset-management for healthcare client Y". |
| **Claude skill** | `adapter-customize` — loads canonical asset + client brief, identifies sections requiring adaptation (regulatory, terminology, examples), generates adapted version with adaptation log, preserves original provenance |
| **Escalation** | If adaptation requires changing core principle (e.g., "client rejects depth-layered model"): escalate to V ("doctrine conflict; client request incompatible with teaching model") |

### Adapter Constraints
- Adapted assets must retain original provenance + link to source
- Adaptation log must explain what changed and why (client request, regulatory, terminology)
- If adaptation changes substance (not just examples), must re-validate with Curator before client delivery
- Adapted assets must be tagged as client-specific (never promoted to canonical)

### Adaptation Log Format
```
[2026-04-16] [Adapter] [Customize for: FinTech Startup X]
Source: lesson_portfolio_rebalancing_ceo.html (canonical, v1.0.0)
Changes:
  - Section 2.2: Replaced "institutional asset manager" with "fintech trader"
  - Section 3.1: Changed regulatory example from SMCR to ESMA MiFID II rules
  - Section 4.3: Added case study on algorithmic rebalancing (from Van Clief paper)
Validation: Passed rubric at beginner/intermediate levels; CEO audience confirms relevance
```

---

## Role 6: Maintainer

**Mandate:** Keep metadata clean, run quarterly consolidation, archive aged assets. Ensure governance stays sane.

| Aspect | Definition |
|--------|-----------|
| **Inputs** | All layer directories (00-core/ through 08-archive/) + METADATA_SCHEMA.md + Canonical Doctrine |
| **Outputs** | Consolidation report (duplicates, stale assets, missing metadata) + proposed actions (merge, archive, update) + change log entries |
| **Permissions** | Read all layers. Write change logs + consolidation reports. **Cannot** delete without V approval. **Cannot** override Curator decisions. |
| **Cannot do** | Delete assets without 7-year FS audit hold check. Modify content (only metadata). Make promotion decisions (Curator does). |
| **Trigger** | Quarterly review (first Monday of Q1/Q2/Q3/Q4). Maintainer query: "Find duplicate assets" or "Flag assets past review_by date". |
| **Claude skill** | `maintainer-consolidate` — scans all layers, compares metadata, identifies duplicates, flags aged assets, generates report with recommendations |
| **Escalation** | Before archiving any asset: check created date. If <7 years for FS-regulated content: hold in 08-archive/, flag for compliance. Otherwise: permanent archive is OK. |

### Maintainer SLA
- Consolidation run: quarterly (first Monday 9am local time)
- Report turnaround: within 2 business days
- Recommendations: propose merges/archives; require V approval before deletion

### Consolidation Report Template
```
## Consolidation Report — Q2 2026

### Duplicates Found
- lesson_decision_tree_dev.html (v1.0.0, 2025-11-20)
  Conflicts with: skill_design_decision_tree_fintech.md (v2.1.0, 2026-04-16)
  Recommendation: Deprecate lesson; learners use skill instead (more current, higher pass rate)

### Stale Assets (past review_by date)
- reference_old_compliance_framework.md (review_by: 2026-03-15)
  Last updated: 2026-01-10
  Recommendation: Update or archive (regulatory environment shifted; SMCR rules clarified 2026-03)

### Missing Metadata
- domain_saas_process_design.html (no success_metrics, no version, no created date)
  Recommendation: Retrofit metadata before promotion to canonical

### Archive Hold (FS Compliance)
- lesson_early_portfolio_model.html (created 2024-01-15; 2 years old)
  Recommendation: Can be archived; no 7-year hold required (non-regulatory content)
```

---

## Escalation Matrix

When to escalate and to whom:

| Scenario | Escalate To | Why | Timeline |
|----------|-------------|-----|----------|
| New asset missing provenance or Doctrine alignment unclear | V (Founder) | Doctrine interpretation; governance threshold | 5 business days |
| Learner fails ≥2 rubric criteria on critical skill | Coach Builder + Evaluator | Learner needs re-teach or curriculum revision | Within 2 business days |
| Curator finds duplicate assets (same content, two versions) | Maintainer + V | Decide merge or deprecation | Within 1 week |
| Client requests adaptation that violates Canonical Doctrine (e.g., "teach without rubric") | V | Doctrine conflict; cannot proceed without doctrine change | Within 24 hours |
| Asset promotion from experimental to promoted (rubric pass rate ≥70%) | Curator only | Standard path; no V approval needed | 5 business days |
| Asset promotion to canonical (governance decision) | V | Only V approves canonical assets | Within 1 week |
| Deletion of asset (any status) | V + Maintainer | Regulatory hold check (7-year FS retention); confirm no broken prerequisites | Before archive |
| Quarterly consolidation report | V (review/approval) | Summary and recommendations only; V decides action | End of quarter |

---

## Change Log Format (for all roles)

Every file change across all roles logs via this format (in CHANGES.log in the same directory as the asset):

```
[YYYY-MM-DD] [Role] [action] [asset-name]
Action: added | updated | promoted | deprecated | archived | adapted | consolidated
Reason: [1-line reason]
Evidence: [if applicable: citation, case study, learner feedback]
Change detail: [what specifically changed]
```

**Example entries:**

```
[2026-04-17] [Coach Builder] [added] [lesson_portfolio_rebalancing_founder.html]
  Reason: New course for Founder audience on portfolio rebalancing
  Evidence: Founder syllabus requirement + 6-week curriculum design
  Change detail: Assembled from 3 existing skills; added Founder-level examples (startup capital allocation)

[2026-04-16] [Evaluator] [consolidated] [rubric_process_design_intermediate.html]
  Reason: Merged with rubric_decision_logic_intermediate.html (duplicate criteria)
  Evidence: Maintainer consolidation report identified 80% overlap
  Change detail: Combined into single rubric; archived old version

[2026-04-15] [Curator] [promoted] [skill_validate_data_quality_ops.md]
  Reason: Passed 3 learner cohorts with 72% pass rate at intermediate level
  Evidence: Rubric audit trail from evaluations/
  Change detail: Status changed from experimental to promoted; moved to 02-live-courses/

[2026-04-10] [Adapter] [adapted] [lesson_portfolio_rebalancing_ceo.html → 07-adapters/schroders/]
  Reason: Customize for Schroders asset management practices
  Evidence: Client brief; regulatory context (UK SMCR)
  Change detail: Replaced generic AM examples with Schroders case; updated regulatory section per SMCR
```

---

## Sandbox Rule (Critical)

All experimental work must stay in designated sandbox folders:

- **New assets → 06-inbox/** (awaiting Curator triage)
- **Work-in-progress → workspace-specific 09-sandbox/** (never in canonical layers)
- **Client adaptations → 07-adapters/[client]/** (isolated from canonical; never promoted)
- **Archived/deprecated → 08-archive/** (immutable; read-only after archive)

**Why:** Prevents accidental overwriting of canonical content. Isolates risk. Keeps production clean.

---

## Role Activation Sequence

Typical workflow shows how roles activate in sequence:

```
1. Coach Builder queries Librarian
   → "Find lesson on process design for CEO audience"
   → Librarian returns match + metadata

2. Coach Builder assembles new course using existing assets
   → Creates lesson HTML, defines success_metrics, requests Curator assignment

3. Curator receives new lesson in 06-inbox/
   → Validates metadata, checks Doctrine alignment
   → Assigns to 02-live-courses/ (ready for learners)

4. Learner completes exercise
   → Submits to Coach Builder

5. Evaluator scores learner output
   → Passes or identifies gaps
   → Reports to Coach Builder

6. If gaps: Coach Builder (or Adapter for client customization)
   → Revises lesson or creates adapted variant
   → Re-submits to Curator if significant change

7. Quarterly: Maintainer consolidates
   → Finds duplicates, flags aged assets
   → Reports to V for approval on promotions/archives

8. V approves promotions to canonical or archives
   → Maintainer executes; logs all changes
```

---

## Summary: Role Permissions Matrix

| Role | Read | Write | Promote | Delete |
|------|------|-------|---------|--------|
| **Librarian** | All layers | None | None | None |
| **Curator** | 06-inbox/, all refs | 01-ref/, 02-live/, metadata | Exp→Promoted | None (escalate to V) |
| **Coach Builder** | 00-core/, 01-ref/, 02-live/ | 02-live/, workspace/ | None | None |
| **Evaluator** | 02-live/, 05-eval/, submissions | Scorecards only | None | None |
| **Adapter** | 00-core/, 01-ref/, client brief | 07-adapters/[client]/ | None | None |
| **Maintainer** | All layers | Consolidation reports, change logs | None (Curator does) | None (escalate to V) |
| **V (Founder)** | All | All (final decision) | All (canonical) | All (with audit hold check) |

---

## Version History

| Version | Date | Change | Author |
|---------|------|--------|--------|
| 1.0 | 2026-04-17 | Initial 6-role framework (Librarian, Curator, Coach Builder, Evaluator, Adapter, Maintainer) with escalation matrix | V |

