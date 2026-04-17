---
name: Metadata Schema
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

# Metadata Schema — Asset Standardization

Every file in the coaching OS carries metadata in YAML frontmatter. This schema ensures:
- Discoverability (Librarian role can find assets)
- Governance (Curator role can triage new content)
- Lifecycle tracking (assets move from experimental → promoted → canonical → deprecated)
- Audit compliance (every asset has provenance, owner, review date)

---

## YAML Frontmatter Spec

All assets must include this frontmatter at the top of the file. Required fields are marked **[req]**; optional are **[opt]**.

```yaml
---
name: [string, req]
type: [string, req]
version: [semver, req]
status: [string, req]
audience: [array, req]
industry: [array, req]
level: [array, req]
provenance: [string, req]
prerequisites: [array, opt]
success_metrics: [string, req for lessons/skills]
tags: [array, opt]
owner: [string, req]
created: [ISO date, req]
updated: [ISO date, req]
review_by: [ISO date, req]
---
```

### Field Definitions

| Field | Type | Required? | Allowed Values | Example | Notes |
|-------|------|-----------|----------------|---------|-------|
| **name** | string | Yes | Free text (≤80 chars) | "Depth-Layered Delivery Framework" | Unique within asset type |
| **type** | string | Yes | lesson \| skill \| rubric \| domain-pack \| doctrine \| template \| exercise \| reference | lesson | Determines folder and naming convention |
| **version** | semver | Yes | X.Y.Z | 1.0.0 or 2.1.3 | Increment on update (minor) or breaking change (major) |
| **status** | string | Yes | canonical \| promoted \| experimental \| deprecated \| archived | experimental | Follows lifecycle (see Status Lifecycle below) |
| **audience** | array | Yes | CEO \| Founder \| Dev \| BA \| All | [CEO, Founder] | One or more; "All" if cross-audience |
| **industry** | array | Yes | all \| asset-management \| healthcare \| saas \| fintech \| operations | [asset-management, fintech] | One or more; "all" if domain-agnostic |
| **level** | array | Yes | beginner \| intermediate \| advanced \| expert | [beginner, intermediate] | One or more; breadth of audience served |
| **provenance** | string | Yes | "created/YYYY-MM-DD" OR "Van Clief & McDermott (2026), p. XX" OR "case study: [client]" | "Van Clief & McDermott (2026), p. 45" | Source of truth; enables evidence tracing |
| **prerequisites** | array | No | Array of asset names | [lesson_process_design_all, skill_data_validation_ops] | What learners must know first; enables sequencing |
| **success_metrics** | string | Yes for lessons/skills | Free text (≤200 chars) | "Learner can design a 3-stage decision tree with ≥2 decision gates and pass rubric at Proficient level" | What "complete" means; non-negotiable for teaching assets |
| **tags** | array | No | Free text keywords | [decision-logic, process-design, asset-management] | For full-text search and discoverability |
| **owner** | string | Yes | Name or email | V \| tobias@process-pro.ai | Who maintains this asset; escalation point |
| **created** | ISO date | Yes | YYYY-MM-DD | 2026-04-17 | Never changes; immutable timestamp |
| **updated** | ISO date | Yes | YYYY-MM-DD | 2026-04-17 | Changes each time asset is modified |
| **review_by** | ISO date | Yes | YYYY-MM-DD | 2026-07-17 | Quarterly review date; asset is flagged if past this date |

---

## Status Lifecycle

Assets progress through states in a directed graph. Never move backward (canonical → experimental is forbidden; create a new asset instead).

```
EXPERIMENTAL
    ↓
 PROMOTED
    ↓
 CANONICAL ─────→ DEPRECATED ─────→ ARCHIVED
    ↓
[stays canonical, no further change]
```

### State Definitions

| State | Meaning | Duration | Action | Escrow |
|-------|---------|----------|--------|--------|
| **experimental** | New asset, testing. Only visible in 06-inbox/ or workspace-specific folders. Not learner-facing. | 0–12 weeks | Curator + Coach Builder iterate. | No external use. Internal testing only. |
| **promoted** | Ready for learners. Has passed rubric at all levels. In 02-live-courses/. Change log curated. | 4–52 weeks | Available to learners; feedback collected. | Can be used in production; tracked for issues. |
| **canonical** | Proven, stable, foundational. In 00-core/ or 01-reference/. Every FS delivery uses it. | indefinite | No changes except errata/clarification. Major rework → deprecate + new asset. | Golden source of truth. |
| **deprecated** | Still available; not recommended. Replaced by newer version. Links to successor asset. | 4–12 weeks | Learners redirected to successor. Change log notes why. | Soft exit; no hard cutoff. |
| **archived** | Removed from active circulation. Retained for audit. Not indexed by Librarian. | indefinite | Accessible via audit trail only. | Compliance requirement; 7-year hold (FS). |

---

## Naming Convention

Files are named to encode type, function, and audience. This enables automated tooling (Librarian agent scans by pattern).

### Pattern by Asset Type

**Lessons (HTML):**
```
lesson_{slug}_{audience}.html
lesson_depth_layered_delivery_ceo.html
lesson_portfolio_rebalancing_dev.html
```

**Skills (Markdown):**
```
skill_{action}_{domain}.md
skill_validate_data_quality_ops.md
skill_design_decision_tree_fintech.md
```

**Rubrics (HTML):**
```
rubric_{course}_{level}.html
rubric_process_design_track1_intermediate.html
rubric_portfolio_rebalancing_expert.html
```

**Domain Packs (HTML):**
```
domain_{industry}_{function}.html
domain_asset_management_compliance.html
domain_healthcare_audit_trail.html
```

**Templates (Markdown):**
```
template_{type}_{use_case}.md
template_decision_tree_portfolio_rebalancing.md
template_audit_log_entry.md
```

**References (Markdown):**
```
reference_{topic}.md
reference_van_clief_mcdermott_2026.md
reference_fca_smcr_rules.md
```

---

## Metadata Examples

### Example 1: Lesson (beginner level, CEO audience)

```yaml
---
name: Depth-Layered Delivery for Decision-Makers
type: lesson
version: 1.0.0
status: promoted
audience: [CEO]
industry: [all]
level: [beginner]
provenance: Van Clief & McDermott (2026), pp. 45–67
prerequisites: [reference_van_clief_mcdermott_2026]
success_metrics: "Learner can describe 3 benefits of depth-layered delivery in enterprise training and identify 1 trade-off"
tags: [learning-design, enterprise-training, competency-development]
owner: V
created: 2026-04-01
updated: 2026-04-15
review_by: 2026-07-15
---
# Depth-Layered Delivery for Decision-Makers
...
```

### Example 2: Skill (operations, intermediate+advanced)

```yaml
---
name: Design a Deterministic Decision Tree
type: skill
version: 2.1.0
status: canonical
audience: [Dev, BA]
industry: [fintech, asset-management]
level: [intermediate, advanced]
provenance: Internal case study: Schroders risk assessment redesign (2025)
prerequisites: [lesson_decision_logic_ba, skill_validate_data_quality_ops]
success_metrics: "Learner designs a decision tree with ≤5 decision gates, documents each path with ≥70% branch coverage, and passes code review"
tags: [decision-logic, process-design, compliance-ready]
owner: tobias@process-pro.ai
created: 2025-11-20
updated: 2026-04-16
review_by: 2026-07-16
---
# Design a Deterministic Decision Tree
...
```

### Example 3: Rubric (intermediate level)

```yaml
---
name: Rubric - Process Design (Intermediate)
type: rubric
version: 1.0.0
status: canonical
audience: [Dev, BA, Founder]
industry: [all]
level: [intermediate]
provenance: Bloom's Taxonomy (Revised, 2001) + ABET engineering outcomes
prerequisites: [lesson_process_design_all]
success_metrics: "Scorer can reliably assign 1–4 points with ≤10% disagreement"
owner: V
created: 2026-01-15
updated: 2026-04-16
review_by: 2026-07-16
---
# Rubric - Process Design (Intermediate)
| Criterion | Novice (1) | Developing (2) | Proficient (3) | Expert (4) |
| --- | --- | --- | --- | --- |
| **Process clarity** | Steps unclear; no sequence | Most steps clear; 1–2 gaps | All steps clear; clear sequence | All steps clear; sequence justified |
...
```

### Example 4: Domain Pack (asset management)

```yaml
---
name: Asset Management Compliance & Process Design
type: domain-pack
version: 1.0.0
status: promoted
audience: [All]
industry: [asset-management]
level: [beginner, intermediate, advanced]
provenance: FCA SMCR Rules 4.1–4.3; internal portfolio rebalancing case study (2025–2026)
prerequisites: [reference_fca_smcr_rules, lesson_decision_logic_ceo]
success_metrics: "Learner can design a compliant portfolio rebalancing process with audit trail and pass FCA scenario test"
tags: [compliance, portfolio-management, audit-trail, asset-management]
owner: V
created: 2026-03-01
updated: 2026-04-16
review_by: 2026-07-16
---
# Asset Management Compliance & Process Design
...
```

---

## Retrofit Instructions (Adding Metadata to Existing HTML)

If you have legacy HTML files without metadata:

1. **Create YAML block** at the very top of the file, before any HTML.
2. **Use HTML comment syntax** to ensure browsers ignore it:

```html
<!--
---
name: [fill in]
type: [fill in]
version: 1.0.0
status: experimental
audience: [fill in]
industry: [fill in]
level: [beginner]
provenance: created/2026-04-17
owner: [fill in]
created: 2026-04-17
updated: 2026-04-17
review_by: 2026-07-17
---
-->

<!DOCTYPE html>
<html>
...
```

3. **Librarian agent** will extract metadata from HTML comments automatically.
4. **Status:** Mark as `experimental` until validated. Curator will audit and promote.

---

## Discoverability & Tooling

### Librarian Search (read-only)
The Librarian role uses this schema to surface assets:
- `type=lesson audience=CEO industry=asset-management` → finds all beginner CEO lessons on AM
- `tag=compliance` → finds all compliance-related assets across types
- `status=canonical` → finds only golden-source assets
- `level=expert provenance~=Van Clief` → finds expert assets grounded in Van Clief research

### Curator Triage (inbox processing)
New assets land in 06-inbox/ with minimal metadata. Curator:
1. Checks `type` is valid
2. Validates `provenance` (is it cited? is it evidence-grounded?)
3. Assigns `audience` + `industry` + `level`
4. Drafts `success_metrics` (if lesson/skill)
5. Moves to appropriate layer (00-core/, 01-reference/, 02-live-courses/, etc.)

### Maintainer Consolidation (quarterly)
Runs at Q1/Q2/Q3/Q4 review:
- Flags all assets past `review_by` date
- Identifies duplicate asset types (two lessons on same topic → consolidate?)
- Proposes status changes (promoted → canonical if >70% pass rate)
- Archives deprecated assets (move to 08-archive/, update change log)

---

## Change Log Format

Every time an asset is modified, log the change (in a file `CHANGES.log` in the same directory as the asset):

```
[2026-04-16] [V] [updated] [lesson_depth_layered_delivery_ceo.html]
  Reason: Clarified example 2 (portfolio rebalancing) per learner feedback
  Evidence: 3/5 learners reported confusion; added 1 reference diagram
  Change: section "Pass 2: Concepts" updated with visual tree

[2026-04-15] [V] [promoted] [skill_validate_data_quality_ops.md]
  Reason: Passed rubric at intermediate level (72% pass rate across 3 cohorts)
  Evidence: rubric_data_validation_intermediate.html audit trail
  Change: status changed from experimental to promoted; moved to 02-live-courses/

[2026-04-10] [Curator] [deprecated] [lesson_old_decision_tree_dev.html]
  Reason: Superseded by skill_design_decision_tree_fintech.md (more current, better rubric)
  Evidence: Curator review; successor has higher pass rate (80% vs 65%)
  Change: Added successor link in header; status changed to deprecated
```

---

## Summary Checklist

Before any asset enters the OS:

- [ ] YAML metadata present and valid (all required fields filled)
- [ ] Type is one of: lesson | skill | rubric | domain-pack | doctrine | template | exercise | reference
- [ ] Audience includes at least one of: CEO | Founder | Dev | BA (or All)
- [ ] Industry is one or more of: all | asset-management | healthcare | saas | fintech | operations
- [ ] Level is one or more of: beginner | intermediate | advanced | expert
- [ ] Provenance is specific (paper citation, case study name, or created/date)
- [ ] If lesson or skill: success_metrics is measurable and observable
- [ ] Owner is identified (for escalation)
- [ ] review_by is 90 days from today (automatic Q1/Q2/Q3/Q4)
- [ ] Tags are 3–5 keywords (for discoverability)

