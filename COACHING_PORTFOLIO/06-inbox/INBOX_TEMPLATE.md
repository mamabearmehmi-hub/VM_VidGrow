---
name: [Clear title, max 50 chars]
type: [insight | feedback | regulation | tool-update | course-note | workflow | new-content]
source: [Where did this come from? Client, paper, regulation, personal observation]
date_added: YYYY-MM-DD
status: experimental
owner: [Your name]
---

# [Title]

## Summary
[2-3 sentences max. What is this? Why does it matter?]

## Which Layer It Affects
Check all that apply:
- [ ] 00-core (canonical doctrine, global rules)
- [ ] 01-domains (vertical packs: asset-management, healthcare, etc.)
- [ ] 02-levels (beginner/intermediate/advanced)
- [ ] 03-skills (reusable workflows, prompt templates)
- [ ] 04-coaching-assets (course materials, analogies, exercises)
- [ ] 05-evaluations (assessment frameworks)

## Which Specific Asset
[If you know: file name or folder path. E.g., "domain_asset_management.html" or "04-coaching-assets/course_icm_foundations.md"]

## Proposed Action
Check one:
- [ ] Update existing asset
- [ ] Create new asset
- [ ] Deprecate / retire
- [ ] Archive for reference

## Evidence
[What makes this reliable? Cite sources.]
- How many clients confirmed? How many sessions?
- Is this regulatory? Link to official guidance.
- Is this from a paper? DOI or URL.
- Is this from personal observation? How many instances?

## Triage Decision
[Curator fills in after review]
- [ ] Promote to [destination layer]
- [ ] Keep experimental (retest in X weeks)
- [ ] Archive (no action needed)
- [ ] Reject (conflicts with doctrine)

## Promoted To
[Curator fills in: where this item lives after promotion. E.g., "01-domains/domain_healthcare.html" or "03-skills/skill_prompt_compliance_gate.md"]

## Review By
[Curator sets quarterly review date: YYYY-MM-DD]

---

# EXAMPLE 1: FCA Regulation Update — Consumer Duty AI Disclosure

---

name: FCA Consumer Duty Update — AI Disclosure
type: regulation
source: FCA Handbook Update (2025-12-15)
date_added: 2026-04-16
status: experimental
owner: V

---

## Summary
FCA expanded Consumer Duty expectations on AI-generated content (December 2025).
Firms must now disclose when advice or recommendations are AI-assisted.
Affects client reporting, investment commentary, and marketing materials—all high-value use cases for our coaching OS.

## Which Layer It Affects
- [x] 00-core (canonical doctrine: kill criteria + constraints)
- [x] 01-domains (all vertical packs: disclosure templates required)
- [x] 04-coaching-assets (course updates: Consumer Duty module needs expansion)

## Which Specific Asset
- 00-core/CLAUDE.md (kill criteria section)
- All files in 01-domains/ (each pack needs disclosure template)
- 04-coaching-assets/consumer_duty_module.md (teaching material update)

## Proposed Action
- [x] Update existing asset
- [x] Create new asset

## Evidence
Source: FCA Handbook, COBS 6.1.5R (updated December 2025)
Official guidance: https://www.fca.org.uk/[guidance link]
Effective date: 2026-04-01 (already in effect)
Impact: All FS clients subject to FCA regulation must comply within 30 days

## Triage Decision (Curator review example)
✅ PROMOTE P1 (urgent regulatory change affecting all clients)
- Priority: Same-day update to canonical doctrine
- Scope: All vertical domain packs must be updated
- Owner: V (doctrine update) + Curator (verify all packs updated)
- Sign-off: Required before any coaching sessions reference old guidance

## Promoted To
- 00-core/CLAUDE.md (new constraint added: "All AI-generated client communications require disclosure footer")
- 03-skills/skill_ai_disclosure_templates.md (new file with 3 pre-written templates)
- 01-domains/domain_asset_management.html (disclosure section added)
- 01-domains/domain_healthcare.html (disclosure section added)
- 04-coaching-assets/consumer_duty_module.md (section expanded with new exercise)

## Review By
2026-05-17 (30-day follow-up to ensure all implementations compliant)

---

# EXAMPLE 2: Client Feedback — Teaching Analogy Confusion

---

name: Proposal System Analogy — Confusion Pattern
type: feedback
source: Client session feedback (3 independent coaches reporting same issue)
date_added: 2026-04-15
status: experimental
owner: Coach_Alice

---

## Summary
Three clients across separate sessions this week reported confusion when learning about ICM architecture using the "proposal → system → implementation" analogy.
Clients understood proposal stage but lost confidence in stage 1 onwards.
New metaphor tested ("factory: design → tooling → production → QA") scored 8.5/10 on clarity vs. old analogy's 5.2/10.

## Which Layer It Affects
- [ ] 00-core
- [x] 02-levels (intermediate-level ICM teaching)
- [ ] 01-domains
- [ ] 03-skills
- [x] 04-coaching-assets (ICM foundations course module)
- [ ] 05-evaluations

## Which Specific Asset
04-coaching-assets/course_icm_foundations.md (section: "Layer 0 to Layer 3 — The Four-Stage Pipeline")

## Proposed Action
- [x] Update existing asset (retire old analogy, introduce new one)

## Evidence
Source: Direct client feedback from 3 independent coaching sessions
Sessions: 2026-04-13 (Client_Founder_Healthcare), 2026-04-14 (Client_COO_AssetMgt), 2026-04-15 (Client_PM_Insurance)
Client names: [anonymized in shared version; Curator has details]
Confidence level: HIGH (pattern = 3+ instances same week = systemic issue)

New factory metaphor testing:
- Clarity score (old analogy): 5.2/10
- Clarity score (new analogy): 8.5/10
- Confidence on core concept (new): 9.1/10
- Willingness to implement (new): 8.8/10

## Triage Decision (Curator review example)
🟡 KEEP EXPERIMENTAL + SCHEDULE RETEST (2 weeks)
- Rationale: High-confidence pattern (3 clients valid) but new metaphor needs broader testing before canonical promotion
- Timeline: Retest with 10+ clients in next cohort (starting 2026-05-01)
- Success metric: New metaphor must score >7.5/10 average clarity to promote to canonical
- Contingency: If scores <7.5/10, iterate or solicit alternative metaphors

## Action Log (for Curator)
1. Coach_Alice: Update 04-coaching-assets/course_icm_foundations.md
   - Keep old analogy with deprecation note ("version: experimental replacement in progress")
   - Add new factory metaphor side-by-side for comparison
   - Mark both as "testing versions — feedback welcome"

2. All 6 coaches: Test new factory metaphor in next 10 client sessions
   - Score clarity on 1-10 scale after explaining
   - Log client type (founder/PM/COO)
   - Capture qualitative feedback ("what clicked?")
   - Add results to this inbox item

3. Decision date: 2026-05-01 (next cohort kickoff)
   - If factory metaphor avg >7.5/10: promote to canonical, retire old analogy
   - If <7.5/10: iterate or revert, document decision in CHANGELOG.md

## Promoted To
[To be filled in post-retest]
- 04-coaching-assets/course_icm_foundations.md (factory metaphor adopted as canonical, old analogy archived)

## Review By
2026-05-01 (retest completion and promotion decision)

---

# How to Use This Template

1. **Copy this file** to 06-inbox/ with a clear name:
   ```
   inbox_[topic]_[date].md
   Example: inbox_fca_consumer_duty_20260416.md
   Example: inbox_teaching_analogy_20260415.md
   ```

2. **Fill in all required fields:**
   - name, type, source, date_added, owner (required)
   - Summary (2-3 sentences, no more)
   - Which Layer It Affects (check boxes, be specific)
   - Which Specific Asset (if known)
   - Proposed Action (check one box)
   - Evidence (cite sources, numbers, validation)

3. **Add to git** and push to main
   ```
   git add 06-inbox/inbox_[topic].md
   git commit -m "inbox: [topic] [type]"
   git push
   ```

4. **Wait for Curator triage** (happens Monday 9am weekly ritual)
   - Curator will fill in "Triage Decision", "Promoted To", "Review By"
   - You'll get a notification in Slack or email

5. **If promoted:** Follow curator's action log, test if needed, update asset
   - Link back to original inbox item (for audit trail)
   - Archive original item to 99-archive/ once done

6. **If kept experimental:** Restest and report back on next review date
   - Curator sets review_by date (usually 2-4 weeks)
   - You re-populate evidence section with new test results
   - Curator decides promote/iterate/archive at review

---

# Field Guidance

## type
Choose ONE:
- **insight** — Research finding, industry pattern, new knowledge
- **feedback** — Direct client observation or suggestion
- **regulation** — FCA, GDPR, SMCR, PRA update
- **tool-update** — Claude feature, API change, library release
- **course-note** — Teaching improvement, analogy, exercise
- **workflow** — Reusable process, prompt template, calculation
- **new-content** — Brand new teaching material, case study, example

## source
Be specific:
- "Client session, 2026-04-15, [client type]"
- "FCA Handbook update, COBS 6.1.5R, effective 2026-04-01"
- "Paper: [Title] by [Author], DOI [...]"
- "Claude feature announcement: [feature], released 2026-04-01"
- "Personal observation, 3 sessions, [dates]"

## status
Always start with `experimental`. Curator changes to `promoted` after triage.

## owner
Who discovered / created this item? Your name or initials.

## Which Layer It Affects
Helps Curator route to right team:
- **00-core** → V (she signs off doctrine changes)
- **01-domains** → Curator (manages vertical packs)
- **02-levels** → Coach Builder (course progression)
- **03-skills** → Coach Builder (reusable workflows)
- **04-coaching-assets** → Coach Builder (teaching materials)
- **05-evaluations** → Curator (assessment design)

## Evidence
Non-negotiable. Examples:
```
HIGH CONFIDENCE:
- 3+ independent clients reported same issue
- FCA official guidance (URL + effective date)
- Peer-reviewed paper (DOI)
- Replicated in 5+ sessions with >80% consistency

MEDIUM CONFIDENCE:
- 2 clients + 1 peer coach observation
- Industry blog + practitioner confirmation
- Case study from known source
- 2-3 successful replications

LOW CONFIDENCE:
- Single client feedback
- Anecdotal observation
- Unverified source
- Single successful test
→ Keep experimental longer; don't promote early
```

## Proposed Action
Clarify what you're asking Curator to do:
- **Update existing:** "Add disclosure template to domain_asset_management.html"
- **Create new:** "Build new skill for Brinson attribution calculation"
- **Deprecate:** "Retire old factory analogy, replace with kitchen metaphor"
- **Archive:** "This is reference material, no action needed"

---

# Quality Checklist Before Submitting

Before you add to git, check:

- [ ] Frontmatter complete (name, type, source, date_added, status, owner)
- [ ] Summary is 2-3 sentences MAX
- [ ] At least one layer checked in "Which Layer It Affects"
- [ ] Proposed Action: exactly one box checked
- [ ] Evidence section is specific (not vague)
- [ ] No placeholder text (e.g., "[INSERT HERE]")
- [ ] File name follows pattern: `inbox_[topic]_[YYYYMMDD].md`
- [ ] Saved to `/06-inbox/` folder
- [ ] Ready for Curator review (no TODOs for you)

---

# Archive Policy

Once Curator triages and promotes your item:

1. Curator moves original inbox file to `99-archive/[filename].md`
2. Promoted asset includes link back to inbox item:
   ```
   Source: See 99-archive/inbox_fca_consumer_duty_20260416.md for original discovery
   ```
3. Original inbox item left intact (for audit trail)
4. Archive folder never purged (7-year retention for regulatory hold)

---

*Template Version: 1.0 | Created: 2026-04-17 | Last Updated: 2026-04-17*
