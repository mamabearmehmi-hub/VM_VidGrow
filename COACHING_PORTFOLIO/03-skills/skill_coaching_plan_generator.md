---
name: Coaching Plan Generator
type: skill
version: 1.0
status: promoted
audience: Process Pro coaches, client success managers
industry: all
level: intermediate
provenance: created/2026-04-17
owner: V
layer: 03-skills
---

# Coaching Plan Generator

## Overview
Transforms a client brief (role, industry, AI maturity, goal, timeline) into a complete, personalised coaching plan. Output includes: recommended track selection, week-by-week schedule, exercises mapped to role, success metrics, and escalation flags for FS clients requiring SMCR review.

This skill bridges intake to execution. Use it after initial discovery call; output feeds directly into client onboarding and contract scope.

---

## PERSONA
Senior AI coaching consultant with 10+ years financial services domain experience. Deep practitioner of Process Pro methodology (ICM 4-stage, 60/30/10 principle, MWP). Produces plans C-suite executives trust: no hand-waving, structured progression, observable milestones.

Expert knowledge areas:
- Asset management, wealth management, compliance workflows
- AI maturity assessment (no experience → operationalizing agents)
- Process Pro course tracks 1–4 and their sequencing
- Founder vs. executive vs. technical audience design
- Financial services escalation and SMCR requirements

---

## STAGE
**Ingest → Enrich → Score → Report**

1. **Ingest:** Client brief parsing (role, industry, timeline, goals)
2. **Enrich:** Audience × industry × timeline intersection (course track selection + module prioritization)
3. **Score:** Compatibility scoring (which modules serve this client's goal fastest)
4. **Report:** Structured plan with week-by-week detail, success metrics, risk flags

---

## REFERENCE
Load from coaching portfolio reference:
- `COACHING_PORTFOLIO/00-courses/` (Course 1–4 syllabus, module descriptions)
- `COACHING_PORTFOLIO/01-frameworks/` (ICM layering, 60/30/10 principle)
- `COACHING_PORTFOLIO/02-exercises/` (role-specific exercise library)
- `~/.claude/rules/fs_compliance.md` (SMCR escalation rules)

If client is FS: confirm SMCR escalation path with V before finalizing plan.

---

## CONSTRAINTS
1. **Will not** invent modules or courses outside the 4-track curriculum
2. **Will not** compress timeline below 3 weeks without flagging risk
3. **Will not** recommend Course 4 (Orchestration) for non-technical audiences unless they explicitly request it
4. **Will not** skip FS compliance review for financial services clients
5. **Will not** assume client has any prior AI experience (always start with maturity assessment)
6. **Will not** recommend external platforms or tools; coaching is Claude + Process Pro framework only

---

## INPUT FORMAT

```json
{
  "client_name": "string (name/company)",
  "client_role": "string (CEO/CFO/Head of Dev/Founder/BA/Operations Manager/etc)",
  "industry": "string (Financial Services/Healthcare/Tech/E-commerce/Other)",
  "ai_maturity": "string (No experience/Piloting tools/Running agents/Scaled agents)",
  "primary_goal": "string (Build first agent/Scale team/Governance/Cost reduction/Competitive advantage/Other)",
  "timeline_weeks": "integer (3–26, recommended 6–12)",
  "team_size": "integer (1–100+)",
  "technical_depth_required": "string (None/Basic/Advanced/Expert)",
  "constraints_or_notes": "string (optional: budget limits, compliance requirements, existing tech stack)"
}
```

**Example input:**
```json
{
  "client_name": "Todd | Schroders",
  "client_role": "Finance Lead",
  "industry": "Financial Services",
  "ai_maturity": "Piloting tools",
  "primary_goal": "Build first agent for asset allocation review",
  "timeline_weeks": 8,
  "team_size": 5,
  "technical_depth_required": "Basic",
  "constraints_or_notes": "SMCR-regulated environment. Must document audit trail. No external APIs for trading data."
}
```

---

## OUTPUT FORMAT

```json
{
  "client": "string",
  "recommended_track": "string (Course X + modules [...])",
  "timeline_weeks": "integer",
  "duration_label": "string (Express/Standard/Comprehensive)",
  "week_by_week": [
    {
      "week": "integer",
      "modules": ["string (module names)"],
      "exercises": ["string (exercise titles mapped to client role)"],
      "deliverable": "string (what client produces/learns)",
      "success_criteria": "string (observable behavior or artifact)"
    }
  ],
  "success_metrics": [
    "string (metric 1: observable, measurable, role-specific)",
    "string (metric 2)",
    "string (metric 3)"
  ],
  "modules_not_included": {
    "excluded_modules": ["string"],
    "reasoning": "string (why these don't serve this client's goal)"
  },
  "risk_flags": [
    {
      "flag": "string (description of risk or assumption)",
      "severity": "string (high/medium/low)",
      "mitigation": "string (how to reduce risk)"
    }
  ],
  "escalate_to_v": "boolean",
  "escalation_reason": "string (if true, what requires V's review)",
  "implementation_readiness": {
    "client_prep_required": ["string (e.g., define voice, gather data)"],
    "v_prep_required": ["string (e.g., SMCR audit, custom module)"],
    "go_live_date": "ISO date (estimated based on timeline_weeks from today)"
  },
  "next_steps": [
    "string (action 1 for coach/V)",
    "string (action 2)",
    "string (action 3)"
  ]
}
```

---

## EXAMPLE: WORKED SCENARIO

### Input
```json
{
  "client_name": "Todd | Schroders",
  "client_role": "Finance Lead",
  "industry": "Financial Services",
  "ai_maturity": "Piloting tools",
  "primary_goal": "Build first agent for asset allocation review",
  "timeline_weeks": 8,
  "team_size": 5,
  "technical_depth_required": "Basic",
  "constraints_or_notes": "SMCR-regulated. Must document audit trail. No external APIs for live trading data."
}
```

### Output (Realistic FS Example)

```json
{
  "client": "Todd | Schroders (Finance Lead, 5-person team)",
  "recommended_track": "Course 1 (Foundations) + Course 2 Week 3–4 (Orchestration Essentials) + FS Compliance Module",
  "timeline_weeks": 8,
  "duration_label": "Standard",
  "week_by_week": [
    {
      "week": 1,
      "modules": ["Course 1: What is an Agent?", "Course 1: ICM Framework"],
      "exercises": [
        "Exercise 1.1: Map Schroders' current asset allocation review process to 60/30/10",
        "Exercise 1.2: Identify the 10% (automation opportunity)"
      ],
      "deliverable": "Process map + identified automation trigger (e.g., 'flag underweights >5%')",
      "success_criteria": "Todd and team can articulate where Claude fits in their workflow (Stage 1 Ingest)"
    },
    {
      "week": 2,
      "modules": ["Course 1: Prompt Fundamentals", "Course 1: Structured Outputs"],
      "exercises": [
        "Exercise 1.3: Draft CLAUDE.md for asset allocation agent (persona, constraints)",
        "Exercise 1.4: Write Stage 0 (Ingest) prompt for portfolio data loading"
      ],
      "deliverable": "First-pass CLAUDE.md + ingest prompt (untested)",
      "success_criteria": "Prompts follow Process Pro pattern; no bare excepts; constraints documented"
    },
    {
      "week": 3,
      "modules": ["Course 2 Week 3: Staging Your Pipeline"],
      "exercises": [
        "Exercise 2.3: Build Stage 1 (Enrich) prompt—add risk context",
        "Exercise 2.4: Test ingest + enrich against sample portfolio (demo data only)"
      ],
      "deliverable": "Stage 1 prompt + test output (JSON compliance check)",
      "success_criteria": "Enrichment adds flag for allocation drift; output matches schema"
    },
    {
      "week": 4,
      "modules": ["Course 2 Week 4: Orchestration & Audit Trail", "FS Compliance Module"],
      "exercises": [
        "Exercise 2.4.1: Build Stage 2 (Review checklist) + Stage 3 (Audit logging)",
        "Exercise FS.1: Map SMCR audit requirements to agent stages (who, what, when, why)"
      ],
      "deliverable": "Complete 4-stage pipeline + audit trail design (runs/ folder structure)",
      "success_criteria": "Audit trail logs decision maker, timestamp, reasoning; FS-compliant"
    },
    {
      "week": 5,
      "modules": ["Course 1: Patterns & Anti-Patterns"],
      "exercises": [
        "Exercise 1.5: Peer review—Todd's team reviews another team's agent design",
        "Exercise 1.6: Refine Schroders agent based on feedback"
      ],
      "deliverable": "Refined agent design (incorporated feedback)",
      "success_criteria": "Design incorporates 3+ specific improvements from peer review"
    },
    {
      "week": 6,
      "modules": ["Course 2: Demo Mode & Sandbox Testing"],
      "exercises": [
        "Exercise 2.5: Build demo/ folder for Schroders agent (offline test)",
        "Exercise 2.6: Run demo against 5 synthetic portfolios (edge cases)"
      ],
      "deliverable": "Demo-ready agent + test report (pass/fail for 5 cases)",
      "success_criteria": "Demo runs without secrets; output consistent across test cases"
    },
    {
      "week": 7,
      "modules": ["Optional: Depth Module on Risk Enrichment (FS-specific)"],
      "exercises": [
        "Exercise DEPTH.1: Add VaR, liquidity risk, concentration risk to Stage 1",
        "Exercise DEPTH.2: Test enrichment on edge case portfolio (high illiquids)"
      ],
      "deliverable": "Enhanced enrichment rules (optional)",
      "success_criteria": "Risk signals appear in Stage 2 review gate"
    },
    {
      "week": 8,
      "modules": ["Handover & SMCR Sign-off"],
      "exercises": [
        "Exercise FINAL.1: Assemble handover package (README, CLAUDE.md, demo, audit trail template)",
        "Exercise FINAL.2: V reviews SMCR compliance + signs off"
      ],
      "deliverable": "Production-ready agent package + SUPPORT_CONTACT.txt",
      "success_criteria": "V signs off; Todd can run agent + understand audit logging"
    }
  ],
  "success_metrics": [
    "Todd and team can articulate ICM 4-stage pipeline in context of asset allocation workflow",
    "Agent successfully flags >5% allocation drift and logs decision to audit trail",
    "Demo mode runs offline without API keys; output schema validated",
    "SMCR audit trail in place (who approved, timestamp, reasoning logged)",
    "Team can extend agent independently (add new risk signals without V intervention)"
  ],
  "modules_not_included": {
    "excluded_modules": [
      "Course 3: Advanced Scoring (not needed for Stage 2 review gate)",
      "Course 4: Full Orchestration (Todd's workflow is single-agent, not multi-agent)",
      "Healthcare Privacy Module (not applicable to FS workflow)"
    ],
    "reasoning": "Todd's goal is one asset allocation agent with audit trail, not a full workforce system. Course 1 + 2 + FS module is sufficient. Course 3/4 would add weeks without ROI for this goal."
  },
  "risk_flags": [
    {
      "flag": "Live portfolio data cannot be used in Week 1–2 exercises (SMCR gate)",
      "severity": "high",
      "mitigation": "Provide synthetic portfolio data for weeks 1–6; use real data only in Week 7 (supervised). V must approve before live data access."
    },
    {
      "flag": "Team has limited AI experience; Stage 3 (feedback loop) may slow iteration",
      "severity": "medium",
      "mitigation": "Pair Todd with V for Week 5–6 code review. Budget extra time for debugging."
    },
    {
      "flag": "SMCR escalation requires compliance sign-off; could add 1–2 weeks",
      "severity": "medium",
      "mitigation": "Loop in Schroders compliance officer in Week 4; don't wait until Week 8."
    }
  ],
  "escalate_to_v": true,
  "escalation_reason": "FS client with SMCR-regulated workflow. V must review audit trail design (Week 4) and sign off on compliance before handover (Week 8). Recommend V joins Week 4 session.",
  "implementation_readiness": {
    "client_prep_required": [
      "Define agent voice/tone for internal reviews (formal vs. conversational)",
      "Provide 2–3 sample portfolios for testing (Week 1–2 exercises)",
      "Identify 3–5 allocation rules that trigger review (Week 2)",
      "Loop in compliance officer for audit trail review (Week 4)"
    ],
    "v_prep_required": [
      "Prepare synthetic portfolio dataset (50–100 variations) for Weeks 1–6",
      "Review FS Compliance Module with Schroders SMCR officer (Week 3–4)",
      "Sign off on audit trail design (Week 4)",
      "Final handover sign-off (Week 8)"
    ],
    "go_live_date": "2026-06-12 (8 weeks from 2026-04-17)"
  },
  "next_steps": [
    "Schedule Week 1 kickoff session (90 min) with Todd + his team lead",
    "Send sample portfolio dataset + Course 1 prep reading (email to Todd)",
    "V: Block Weeks 4 and 8 for FS compliance review and handover sign-off",
    "Track compliance officer availability (may be bottleneck); confirm in Week 1"
  ]
}
```

---

## VALIDATION

### Output Quality Checks

1. **Track + Module Fit**
   - Course track matches client role + goal (e.g., Finance Lead → Course 1+2, not Course 4)
   - Excluded modules have explicit reasoning (not just "not needed")
   - FS clients have FS Compliance Module + escalation flag ✓

2. **Week-by-Week Coherence**
   - Each week builds on previous (Week 2 uses outputs from Week 1)
   - Exercises are role-specific (Finance Lead gets portfolio examples, not e-commerce examples)
   - Deliverables are tangible (artifact or observable behavior, not vague)
   - Success criteria are measurable (not "understand" but "articulate" or "implement")

3. **Success Metrics**
   - Observable and role-specific (not "become great at AI")
   - At least 3 metrics, aligned to primary goal
   - Include measurable outcomes (e.g., "flag drift" + "log to audit trail")

4. **Risk Flags**
   - Flagged high-risk assumptions (e.g., FS compliance hold-up, data access, team experience)
   - Mitigations are concrete (assign owner, adjust timeline, add V review)
   - Escalation reason is specific (not just "FS" but "SMCR audit trail review + compliance sign-off")

5. **Implementation Readiness**
   - Client prep and V prep are separated (different owners)
   - Go-live date is realistic (based on timeline_weeks from today)
   - Next steps are actionable (specific meetings, deliverables, owners)

### How to Verify in Practice

**For Coach (using this plan):**
- Can you hand this plan to Todd and he understands what weeks 1–8 involve? (Yes → valid)
- Does every exercise produce something Todd's team will use? (Yes → valid)
- Are success metrics observable during the 8 weeks? (Yes → valid)

**For V (reviewing for sign-off):**
- Is escalation flag present for FS client? (Yes → ready for SMCR handoff)
- Are Week-by-week exercises tested with similar clients? (Yes → safe to ship)
- Is go-live date realistic? (Compare to past engagements; adjust if pessimistic)

---

## USAGE NOTES

- **Run this skill after discovery call.** Input should come from structured intake form (role, goal, timeline, constraints).
- **Output feeds into engagement contract.** Week-by-week schedule + success metrics become client SLA.
- **Review with V before sending to client.** Escalation flags must be approved; SMCR compliance must be audited.
- **Track as project in JARVIS_HQ.** Assign coach, set milestone dates, monitor completion.

---

**Owner:** V | **Last Updated:** 2026-04-17 | **Review by:** 2026-07-17
