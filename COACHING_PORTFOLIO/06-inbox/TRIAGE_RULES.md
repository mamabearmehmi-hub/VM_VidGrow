---
name: Triage Rules
type: doctrine
version: 1.0
status: canonical
audience: [All]
layer: 06-inbox
owner: V
created: 2026-04-17
review_by: 2026-07-17
---

# Triage Rules: Self-Healing Inbox System

The coaching portfolio is a living system. New insights, client feedback, regulations, and failed analogies land in the inbox weekly. This file governs what happens to them.

**Goal:** Turn raw input into promoted, documented assets without drowning in content.

---

## What Belongs in Inbox

New items land here if they meet ANY of these criteria:

1. **New Knowledge** — industry pattern, research finding, regulatory update that changes doctrine
   - Example: "FCA just updated Consumer Duty guidance on AI disclosure"
   - Example: "Found a better 60/30/10 split for ESG scoring"

2. **Client Feedback** — direct observation from a coaching session
   - Example: "Three clients this week asked about GDPR in AI pipelines"
   - Example: "Proposal system analogy confused founders—need better metaphor"

3. **Improved Workflow** — a skill or process that works in 3+ sessions
   - Example: "The Brinson attribution rules work. Reusable workflow ready."
   - Example: "New prompt template for client emails cut review time by 30%"

4. **New Regulation** — FCA/GDPR/SMCR change that affects doctrine
   - Example: "PRA guidance on AI governance in investment banks (Dec 2025)"

5. **Tool Update** — new Claude feature, API change, library update
   - Example: "Claude 4.5 can now handle 200K context—refactor long docs"

6. **Failed Analogy** — teaching metaphor that doesn't land
   - Example: "The 'blueprint vs. building' analogy confuses PMs—retire it"

7. **New Industry Pattern** — emerging workflow in a vertical
   - Example: "Three asset managers now use AI for client email drafts—document it"

---

## Triage Decision Tree

When you pull an inbox item, follow this tree. It takes 2 minutes per item.

```
    START: New item in inbox
           |
           v
    1. Is this NEW KNOWLEDGE that changes doctrine?
           YES → Canonical Review (Curator + V sign-off)
           NO  → Go to 2
           |
           v
    2. Is this industry-specific (vertical pack material)?
           YES → Domain Pack Update (Curator role)
           NO  → Go to 3
           |
           v
    3. Is this a reusable workflow or prompt?
           YES → Skill Pack Addition (Coach Builder role)
           NO  → Go to 4
           |
           v
    4. Is this a course improvement (teaching note)?
           YES → Coaching Asset Update (Coach Builder role)
           NO  → Go to 5
           |
           v
    5. Is this unvalidated / experimental?
           YES → Keep in inbox (mark: status: experimental)
           NO  → Promote to appropriate layer
```

---

## Promotion Criteria

Before moving ANY item from inbox → promoted layer, ALL of these must be true:

- [ ] **Used successfully in 3+ sessions** (or 2+ sessions + peer validation)
- [ ] **No conflict with canonical doctrine** (Curator checks against 00-core/)
- [ ] **Metadata complete** (name, type, version, status, owner, created date)
- [ ] **Evidence documented** (source, provenance, who validated it)
- [ ] **Review-by date set** (quarterly review schedule baked in)
- [ ] **Owner assigned** (who maintains this asset going forward?)
- [ ] **One peer sign-off** (not just creator; 👀 from another Coach)

---

## Anti-Patterns (Never Do These)

| Anti-Pattern | Why It Kills the System | Fix |
|------|------|------|
| Promoting untested content to canonical | Pollution. If it fails in production, doctrine breaks. | Keep in experimental 6+ weeks. Min 3 successful sessions. |
| Modifying canonical assets directly | No version history. Can't rollback if change breaks downstream. | Always create new version + date. Archive old version. |
| Deleting items from inbox | Information loss. You'll need it later for audit/context. | Archive to 99-archive/. Keep metadata. |
| Merging domain-specific into canonical | Vertical content bleeds into foundation. Confuses other verticals. | Keep domain packs isolated. Cross-reference only. |
| Skipping Curator review for "small" changes | Drift accumulates. 10 "small" changes = systematic corruption. | Curator reviews EVERY promotion, even typos. |

---

## Inbox File Format

When you create a new item, copy this template and fill it in. Keep it simple—if you spend >10 min writing, simplify.

```yaml
---
name: [Clear title, max 50 chars]
type: [insight | feedback | regulation | tool-update | course-note | workflow | new-content]
source: [Where did this come from?]
date_added: [YYYY-MM-DD]
status: experimental  # (default; changes to promoted after triage)
owner: [Your name]
---

## Summary
[2-3 sentences. What is this? Why does it matter?]

## Which Layer It Affects
- [ ] 00-core (canonical doctrine)
- [ ] 01-domains (vertical packs: asset management, healthcare, etc.)
- [ ] 02-levels (beginner/intermediate/advanced)
- [ ] 03-skills (reusable workflows/prompts)
- [ ] 04-coaching-assets (course materials, analogies, exercises)
- [ ] 05-evaluations (assessment frameworks)

## Which Specific Asset
[File name, e.g., "domain_asset_management.html" or "skill_brinson_attribution.md"]

## Proposed Action
[ ] Update existing asset
[ ] Create new asset
[ ] Deprecate / retire
[ ] Archive for reference

## Evidence
[What makes this reliable? Client feedback count? Regulatory source? Peer validation?]

## Triage Decision (Curator fills in)
[ ] Promote to [layer/folder]
[ ] Keep experimental (retest in 4 weeks)
[ ] Archive (no action needed)
[ ] Reject (conflicts with doctrine)

## Promoted To
[Once triaged: "01-domains/domain_healthcare.html" or "03-skills/skill_prompt_compliance_gate.md"]

## Review By
[Curator sets next review date: YYYY-MM-DD]
```

---

## Promotion Workflow by Type

### Type: Insight (New Knowledge)
**Example:** "FCA Consumer Duty now covers AI-generated advice recommendations."

**Path:**
1. Add to inbox with source (FCA official guidance URL)
2. Curator reviews: does this contradict current doctrine?
3. If conflict: schedule call with V to discuss
4. If aligned: create CLAUDE.md section or update ref/ file
5. Archive original inbox item with pointer to promoted location

**Timeline:** Same day if regulatory. 2-3 days if non-urgent.

---

### Type: Feedback (Client Observation)
**Example:** "Three clients said the proposal system analogy confused them."

**Path:**
1. Add to inbox with session dates and client names (anonymized if needed)
2. Curator: is this a pattern (3+ clients) or one-off?
3. If pattern: flag for Coach Builder to revise teaching asset
4. If one-off: keep in experimental. Retest in next 5 sessions.
5. Once retired/updated: document change in CHANGELOG.md

**Timeline:** Coach Builder decides. Usually 1-2 weeks.

---

### Type: Workflow (Reusable Process)
**Example:** "Brinson attribution rules work. Built reusable calculation engine."

**Path:**
1. Add to inbox with code/template + test results
2. Curator: validate this works in 3+ sessions without modification
3. Once validated: extract to 03-skills/skill_brinson_attribution.md
4. Add CLAUDE.md + example runs
5. Promote with pinned review date (3 months)

**Timeline:** Coach Builder owns. Usually 2-4 weeks.

---

### Type: Regulation (FCA/GDPR/SMCR Update)
**Example:** "PRA issues new guidance on AI governance (2025-12-01)."

**Path:**
1. Add to inbox with regulation URL + summary
2. Curator: prioritize by impact (P1 = affects kill criteria, P2 = documentation, P3 = future reference)
3. P1: urgent call with V to update 00-core or relevant domain pack
4. Update CHANGELOG.md with regulation + effective date
5. Archive with link to updated asset

**Timeline:** P1 same day. P2 within 2 days. P3 within 1 week.

---

### Type: Tool Update (Claude, API, Library)
**Example:** "Claude 4.5 supports 200K context—can consolidate long reference files."

**Path:**
1. Add to inbox with version + release notes URL
2. Curator: does this unlock new capability or break existing code?
3. If new capability: add to ref/capabilities.md + flag for skill exploration
4. If breaking: create urgent fix + test
5. Archive with link to implemented change

**Timeline:** Breaking changes = same day. New capabilities = 1 week exploration.

---

### Type: Course Note (Teaching Improvement)
**Example:** "Try explaining 60/30/10 via client success stories instead of abstract rules."

**Path:**
1. Add to inbox with background (session context, why it worked)
2. Curator: is this an isolated observation or systematic pattern?
3. If pattern (3+ sessions): Coach Builder updates teaching guide
4. Create new coaching asset with updated analogy
5. Archive old version with version note

**Timeline:** Coach Builder owns. Usually 1-2 weeks.

---

## Weekly Triage Ritual (15 minutes)

Every Monday 9am, run this:

1. **Pull all inbox items** from 06-inbox/ with status: experimental
   - Count them
   - Sort by type

2. **For each item (2 min per item):**
   - Read summary + evidence
   - Run through decision tree
   - Mark: promote | keep | archive
   - Tag owner if action needed

3. **Batch promote** (5 min):
   - Move approved items to destination folders
   - Update metadata (review_by date, owner, promoted_to)
   - Archive original inbox file to 99-archive/

4. **Schedule follow-ups** (3 min):
   - Coach Builder: any workflow updates?
   - Curator: any doctrine conflicts?
   - V: any regulatory escalations?

5. **Update CHANGELOG.md** (2 min):
   - Log all promotions + new promoted assets
   - Note any retirements or deprecations

---

## Inbox Governance

**Who can add?**
- Any Coach, Curator, or V
- Items added must follow template format

**Who can promote?**
- Curator only (with V sign-off for canonical changes)
- Coach Builder can mark for promotion, Curator finalizes

**Who owns the ritual?**
- Curator runs weekly triage
- V spot-checks monthly (picks 3 random items, validates triage quality)

**What if there's disagreement?**
- Curator + Coach Builder can't agree → escalate to V
- V decides + documents reasoning in CHANGELOG.md

**How long can items stay experimental?**
- Max 12 weeks
- If not promoted by week 12: archive as "no sufficient evidence"

---

## Anti-Drift Checks

**Monthly (by Curator):**
- Are any canonical rules older than 6 months without review? → Schedule update
- Are any experimental items now proven? → Promote or archive
- Any items blocking other work? → Escalate

**Quarterly (by V):**
- Spot-check: are triage decisions consistent with doctrine?
- Any duplicates across layers? → Consolidate
- Any items that should be deprecated? → Retire

**Annually (by V + Coaches):**
- Full audit: inbox → promoted → canonical pipeline clean?
- Update this triage rules file if process has changed
- Measure: average time from inbox → promoted (target: <2 weeks)

---

## Template: Tracking Triage Progress

Copy this into CHANGELOG.md each week:

```
## Triage Log [2026-04-17]

**Items in inbox:** 8
**Promoted:** 3
**Kept experimental:** 4
**Archived:** 1

**Promotions:**
- [ ] insight_consumer_duty_ai.md → 00-core/ (canonical review needed)
- [ ] workflow_brinson_attribution.md → 03-skills/ (ready to promote)
- [ ] feedback_proposal_analogy.md → 04-coaching-assets/ (revise teaching guide)

**Experimental (retest in 4 weeks):**
- [ ] new_tool_claude_200k_context.md (evaluating impact)
- [ ] client_feedback_gdpr_questions.md (monitor pattern)
- [ ] regulation_pra_ai_governance.md (waiting for final guidance)
- [ ] course_note_attribution_teaching.md (test in next cohort)

**Archived:**
- [ ] old_reference_healthcare_v0.2.md (superseded by v0.3)

**Escalations:**
- [ ] Consumer Duty change → V call scheduled 2026-04-20

**Next triage:** 2026-04-24
```

---

## Example: Real Inbox Items

Below are two real examples showing how triage works.

### Example 1: FCA Regulation Update

**Inbox Item:**

```yaml
---
name: FCA Consumer Duty Update — AI Disclosure
type: regulation
source: FCA Handbook Update (2025-12-15)
date_added: 2026-04-16
status: experimental
owner: V
---

## Summary
FCA expanded Consumer Duty expectations on AI-generated content (Dec 2025).
Firms must now disclose when advice/recommendations are AI-assisted.
Affects client reporting, investment commentary, marketing materials.

## Which Layer It Affects
- [x] 00-core (canonical doctrine: kill criteria + constraints)
- [x] 01-domains (all vertical packs: disclosure templates)
- [x] 04-coaching-assets (course updates: Consumer Duty module)

## Proposed Action
- [x] Update existing asset (kill criteria in 00-core)
- [x] Create new asset (disclosure template in 03-skills)

## Evidence
Source: FCA Handbook, COBS 6.1.5R (updated version Dec 2025)
Official guidance: https://www.fca.org.uk/[...]
Effective: 2026-04-01 (already in effect)

## Triage Decision
[Curator fills in]
✅ PROMOTE P1: Update canonical doctrine + all domain packs
Owner: V + Curator
Review by: 2026-05-17 (30 days to ensure all packs updated)
```

**Curator triage decision:**

```
DECISION: Promote P1 (urgent regulatory change)

ACTION LOG:
1. V updates 00-core/kill_criteria.md:
   - Add: "Trading recommendations must disclose AI assistance"
   - Add: "Marketing materials must flag AI-generated content"
   - Reference: FCA COBS 6.1.5R (Dec 2025)

2. Create new skill: 03-skills/skill_ai_disclosure_templates.md
   - Template 1: Client report footer disclosure
   - Template 2: Email signature for AI-drafted messages
   - Template 3: Marketing disclaimer for AI copy
   - FCA-compliant language pre-written
   - Usage examples from each vertical

3. Update all domain packs in 01-domains/:
   - domain_asset_management.html: add disclosure section
   - domain_healthcare.html: add disclosure section
   - [all others]: same

4. Update coach course in 04-coaching-assets/:
   - consumer_duty_module.md: expand AI disclosure section
   - Add new exercise: "Draft a report footer that discloses AI help"

5. Archive original inbox item: 99-archive/inbox_fca_consumer_duty_20260416.md

REVIEWED BY: V + Curator
SIGN-OFF: 2026-04-17 12:30pm
NEXT REVIEW: 2026-05-17 (30 days to validate all implementations)
```

---

### Example 2: Client Feedback on Teaching

**Inbox Item:**

```yaml
---
name: Proposal System Analogy — Confusion Pattern
type: feedback
source: Client session feedback (3 coaches reporting same issue)
date_added: 2026-04-15
status: experimental
owner: Coach_Alice
---

## Summary
Three clients this week confused by the "proposal → system → implementation" analogy
when learning about ICM architecture. Metaphor doesn't stick. Suggests better metaphor needed:
kitchen (recipe → prep → cooking → plating) or factory (design → tooling → production → QA).

## Which Layer It Affects
- [ ] 00-core
- [ ] 01-domains
- [x] 02-levels
- [ ] 03-skills
- [x] 04-coaching-assets (ICM teaching module)
- [ ] 05-evaluations

## Which Specific Asset
04-coaching-assets/course_icm_foundations.md (section: "Ingest-Enrich-Score-Report")

## Proposed Action
- [x] Update existing asset (retire old analogy, add new one)

## Evidence
Client feedback count: 3 separate clients / 3 coaches
Sessions: 2026-04-13, 2026-04-14, 2026-04-15
Client names: [anonymized in shared version]
Confidence: HIGH (pattern = 3+ observations)

New metaphor testing: "Factory model" scored 8.5/10 on clarity (vs old 5.2/10)

## Triage Decision
[Curator fills in]
Keep experimental → retest in next cohort (2 weeks)
```

**Curator triage decision:**

```
DECISION: Keep Experimental + Schedule Retest

REASONING:
- High-confidence pattern (3 clients = valid feedback)
- New metaphor (factory) shows promise but needs broader testing
- Don't promote to canonical yet; test with 10+ more clients first
- Timeline: 2 weeks (next cohort starts 2026-05-01)

ACTION LOG:
1. Coach_Alice: Update course_icm_foundations.md
   - Keep old analogy (with deprecation note)
   - Add new factory metaphor side-by-side
   - Mark both as "testing version"

2. All coaches: Test new factory metaphor in next 10 client sessions
   - Score clarity on 1-10 scale
   - Log feedback in this inbox item
   - Report back 2026-05-01

3. If new metaphor scores >7.5/10 average: promote to canonical
   - Retire old analogy completely
   - Update all references in 04-coaching-assets/
   - Archive inbox item with promotion link

4. If scores <7.5/10: iterate on metaphor or revert
   - Go back to drawing board
   - Solicit new metaphor ideas

OWNER: Coach_Alice (monitoring retest)
REVIEW BY: 2026-05-01 (retest completion date)
FOLLOW-UP: Curator decides promote/iterate on 2026-05-02
```

---

## Resources

- **Metadata format:** YAML frontmatter (copy template above)
- **Archive location:** 99-archive/[item_name]_[date].md
- **Changelog location:** CHANGELOG.md (updated weekly)
- **Decision tree:** See ASCII diagram above
- **Promotion criteria checklist:** See bulleted list in "Promotion Criteria" section

---

*Last Updated: 2026-04-17 | Version: 1.0 | Owner: V*
