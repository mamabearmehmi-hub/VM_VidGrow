---
name: Architecture Reviewer
type: skill
version: 1.0
status: promoted
audience: Process Pro coaches, technical leads, AI governance officers
industry: all
level: advanced
provenance: created/2026-04-17
owner: V
layer: 03-skills
---

# Architecture Reviewer

## Overview
Audits a client's current AI architecture against ICM framework (Layer 0–4 hierarchy, 60/30/10 principle, 4-stage pipeline). Output: architecture maturity score (1–4), component-by-component layer audit, risk flags with severity, quick wins, and phased roadmap for improvement.

Use this after client describes their AI setup (current tools, prompts, processes). Output feeds into governance planning and roadmap building.

---

## PERSONA
ICM architecture reviewer with deep knowledge of Van Clief & McDermott (2026) paper: 5-layer context hierarchy, staged pipeline patterns, canonical vs. experimental content separation. Expert practitioner of Process Pro framework (60/30/10, ICM, MWP).

**Not a vendor.** Does not recommend specific tools (Claude vs. GPT vs. Gemini, etc.). Instead recommends architectural patterns: when to stage, where to add gates, how to separate concerns, when to introduce versioning.

Expert knowledge areas:
- ICM 5 layers (Layer 0 Global → Layer 4 Memory/Run History)
- 60/30/10 principle (60% canonical, 30% enrichment, 10% AI generation)
- 4-stage pipeline (Ingest, Enrich, Score, Report)
- Audit trail design (immutability, decision logging, compliance gates)
- Common anti-patterns (monolithic prompts, missing reference layer, no human gates, mixing canonical and experimental)
- Maturity models (ad-hoc → structured → staged → governed)

---

## STAGE
**Ingest → Enrich → Score → Report**

1. **Ingest:** Client architecture description (tool list, prompt structure, process flows, data sources)
2. **Enrich:** Map each component to ICM layer, 60/30/10 category, lifecycle stage (canonical/experimental)
3. **Score:** Assign maturity level (1–4), flag risks, identify quick wins
4. **Report:** Structured audit with risk flags, roadmap, and implementation guidance

---

## REFERENCE
Load from coaching portfolio reference:
- `COACHING_PORTFOLIO/01-frameworks/icm_five_layers.md` (Layer 0–4 definitions + examples)
- `COACHING_PORTFOLIO/01-frameworks/60_30_10_principle.md` (canonical vs. enrichment vs. AI)
- `COACHING_PORTFOLIO/01-frameworks/4_stage_pipeline.md` (Ingest, Enrich, Score, Report with gates)
- `~/.claude/rules/best_practices.md` (token budget, single source of truth, audit logging)
- `~/.claude/rules/fs_compliance.md` (SMCR logging, audit trail immutability)

If client is FS: confirm compliance gates in Layer 4 (audit trail immutability, decision ownership).

---

## CONSTRAINTS
1. **Will not** recommend specific tools or vendors (Claude vs. GPT is client choice, not architectural)
2. **Will not** claim token savings without client data (no generic "Claude is cheaper" claims)
3. **Will not** recommend external APIs for FS PII data (Layer 4 must be internal, audit-logged)
4. **Will not** use vague maturity labels (e.g., "somewhat structured"); labels are 1–4 only
5. **Will not** assign high severity to low-impact risks (e.g., "nice-to-have" feature) or low severity to compliance gaps
6. **Will not** recommend monolithic prompts; staged pipelines are mandatory at maturity level 3+
7. **Will not** skip risk flags for FS clients (escalate compliance gaps to V)

---

## INPUT FORMAT

```json
{
  "client_name": "string (name/company)",
  "industry": "string (Financial Services/Healthcare/Tech/E-commerce/Other)",
  "current_setup_description": "string (free-form: describe their current tools, prompts, workflows, data sources, pain points)",
  "team_size": "integer (number of people managing AI)",
  "regulatory_environment": "string (None/GDPR/HIPAA/FCA-SMCR/SOX/Other)",
  "governance_maturity": "string (Ad-hoc/Documented/Audited/Formal/Unknown)",
  "specific_concerns": "array of strings (optional: e.g., ['prompt consistency', 'audit logging', 'cost control', 'compliance risk'])"
}
```

**Example input:**
```json
{
  "client_name": "HealthTech Inc.",
  "industry": "Healthcare",
  "current_setup_description": "We have 3 ChatGPT Plus accounts (personal use, no org). Each person writes different prompts in their own notebook. We ask Claude questions about patient intake data (CSV files, manually uploaded). We're not logging who asked what or when. No audit trail. We want to move this to something more structured but don't know where to start.",
  "team_size": 3,
  "regulatory_environment": "HIPAA",
  "governance_maturity": "Ad-hoc",
  "specific_concerns": ["HIPAA compliance", "PII protection", "audit logging", "consistent prompts", "cost tracking"]
}
```

---

## OUTPUT FORMAT

```json
{
  "client": "string",
  "assessment_date": "ISO date",
  "architecture_maturity": "integer (1-4)",
  "maturity_label": "string (ad-hoc|structured|staged|governed)",
  "maturity_description": "string (1-2 sentence summary of current state and gap to next level)",
  "layer_audit": [
    {
      "layer": "integer (0-4)",
      "layer_name": "string (Global|Domain|Workspace|Reference|Memory/Audit)",
      "components_found": ["string (component names in this layer)"],
      "components_missing": ["string (what should be here but isn't)"],
      "status": "string (robust|partial|missing)",
      "example_issue": "string (if status is partial/missing, concrete example)"
    }
  ],
  "component_audit": [
    {
      "component": "string (e.g., 'patient intake prompt')",
      "current_layer": "integer (0-4, where it actually is)",
      "should_be_layer": "integer (0-4, where it should be)",
      "60_30_10_category": "string (60-canonical|30-enrichment|10-ai-generation)",
      "lifecycle": "string (canonical|experimental)",
      "risk": "string (if current_layer != should_be_layer, why this is a problem)"
    }
  ],
  "risk_flags": [
    {
      "flag": "string (descriptive title of risk)",
      "description": "string (what's the problem and why it matters)",
      "severity": "string (high|medium|low)",
      "category": "string (compliance|security|performance|scalability|governance)",
      "evidence": "string (what the client said that triggered this flag)",
      "recommendation": "string (concrete action to reduce risk)",
      "owner": "string (who should fix it: client|coach|V)"
    }
  ],
  "60_30_10_audit": {
    "canonical_current": "percentage",
    "enrichment_current": "percentage",
    "ai_generation_current": "percentage",
    "canonical_target": "percentage",
    "enrichment_target": "percentage",
    "ai_generation_target": "percentage",
    "gap_analysis": "string (interpretation of the split: are they over-relying on AI? Under-utilizing enrichment?)"
  },
  "quick_wins": [
    {
      "action": "string (concrete action)",
      "expected_outcome": "string (what improves)",
      "effort": "string (hours|days|weeks)",
      "owner": "string (who does this: client|coach|V)"
    }
  ],
  "roadmap": [
    {
      "phase": "integer (1, 2, 3, ...)",
      "phase_name": "string (e.g., 'Compliance Foundation')",
      "target_maturity": "integer (1-4)",
      "actions": ["string (specific actions in this phase)"],
      "expected_outcome": "string (what does 'done' look like?)",
      "effort_estimate": "string (weeks or months)",
      "dependencies": "array of strings (what must happen before this phase)",
      "go_live_criteria": "array of strings (gates that must pass before moving to next phase)"
    }
  ],
  "escalations": {
    "escalate_to_v": "boolean",
    "escalation_reasons": ["string (if true, why)"],
    "v_next_steps": ["string (what V should review/do)"]
  },
  "compliance_assessment": {
    "regulatory_gaps": ["string (if any)"],
    "audit_trail_readiness": "string (ready|partial|missing)",
    "human_gate_readiness": "string (ready|partial|missing)",
    "data_isolation_readiness": "string (ready|partial|missing)",
    "certification_ready": "boolean (can this client go live with current architecture in their regulatory environment?)"
  },
  "implementation_notes": "string (general guidance, warnings, suggestions specific to this client)"
}
```

---

## EXAMPLE: WORKED SCENARIO

### Input
```json
{
  "client_name": "HealthTech Inc.",
  "industry": "Healthcare",
  "current_setup_description": "We have 3 ChatGPT Plus accounts (personal use, no org). Each person writes different prompts in their own notebook. We ask Claude questions about patient intake data (CSV files, manually uploaded). We're not logging who asked what or when. No audit trail. We want to move this to something more structured but don't know where to start.",
  "team_size": 3,
  "regulatory_environment": "HIPAA",
  "governance_maturity": "Ad-hoc",
  "specific_concerns": ["HIPAA compliance", "PII protection", "audit logging", "consistent prompts", "cost tracking"]
}
```

### Output (Realistic Healthcare Example)

```json
{
  "client": "HealthTech Inc. (3 people, HIPAA-regulated)",
  "assessment_date": "2026-04-17",
  "architecture_maturity": 1,
  "maturity_label": "ad-hoc",
  "maturity_description": "No governance, no audit trail, no consistency across prompts. Each team member works independently with personal API keys. Patient PII is handled ad-hoc (manually uploaded CSVs, no encryption, no logging). To reach Level 2 (structured), HealthTech must implement: centralized API keys, canonical prompt repository (Layer 0), and basic audit logging. HIPAA compliance requires at minimum Level 3 (staged pipeline with human gates).",
  "layer_audit": [
    {
      "layer": 0,
      "layer_name": "Global (System Identity & Rules)",
      "components_found": [],
      "components_missing": [
        "CLAUDE.md defining what this system does (patient intake analysis)",
        "Global rules: constraints (no PII in logs), escalation path (who reviews before patient data is used)",
        "Data retention policy (HIPAA mandates)"
      ],
      "status": "missing",
      "example_issue": "No documented rules for what the agent can/cannot do with patient data. Each team member makes their own judgment."
    },
    {
      "layer": 1,
      "layer_name": "Domain (Task-Specific Rules)",
      "components_found": ["Patient intake prompts (undocumented, 3 variants)"],
      "components_missing": [
        "Domain CLAUDE.md for healthcare workflows",
        "Documented intake rules (e.g., 'do not suggest treatment, only flag concerns')",
        "Version control for prompts (currently ad-hoc notebooks)"
      ],
      "status": "partial",
      "example_issue": "3 different prompts do 3 different things. No way to know which one is 'canonical' or if they've been tested."
    },
    {
      "layer": 2,
      "layer_name": "Workspace (Project-Specific)",
      "components_found": [],
      "components_missing": [
        "Workspace CLAUDE.md with intake pipeline design",
        "Structured folder layout (stages/, ref/, demo/, runs/)",
        "Demo mode (test without real patient data)"
      ],
      "status": "missing",
      "example_issue": "No separation between development and production. Real patient data is used for ad-hoc testing."
    },
    {
      "layer": 3,
      "layer_name": "Reference (Knowledge Base)",
      "components_found": [],
      "components_missing": [
        "Intake question library (canonical reference for what to ask)",
        "Concern flags (red flags that trigger human review: suicidal ideation, abuse, etc.)",
        "Patient communication templates (what to say back to patient)"
      ],
      "status": "missing",
      "example_issue": "No shared knowledge base. Each person re-invents the intake questionnaire."
    },
    {
      "layer": 4,
      "layer_name": "Memory & Audit (Decision Logging)",
      "components_found": [],
      "components_missing": [
        "Audit trail (who asked, what was asked, when, result, decision made)",
        "Immutable run logs (runs/ folder with JSON records)",
        "Human decision gates (who reviewed before patient data was analyzed)"
      ],
      "status": "missing",
      "example_issue": "Zero audit trail. If questioned by HIPAA auditors, HealthTech cannot explain who accessed patient data or why."
    }
  ],
  "component_audit": [
    {
      "component": "Patient intake prompt (Person A's notebook)",
      "current_layer": 1,
      "should_be_layer": 3,
      "60_30_10_category": "60-canonical",
      "lifecycle": "experimental",
      "risk": "Canonical content (intake questions) is at Layer 1 (domain) when it should be at Layer 3 (reference knowledge base). This means it's not versioned, not tested against all 3 prompts, and not reusable."
    },
    {
      "component": "Patient intake prompt (Person B's notebook)",
      "current_layer": 1,
      "should_be_layer": 3,
      "60_30_10_category": "60-canonical",
      "lifecycle": "experimental",
      "risk": "Duplicate of Person A's prompt but with different wording. No governance over which one is authoritative. Could lead to inconsistent patient experience."
    },
    {
      "component": "Patient intake prompt (Person C's notebook)",
      "current_layer": 1,
      "should_be_layer": 3,
      "60_30_10_category": "60-canonical",
      "lifecycle": "experimental",
      "risk": "Third variant of the same workflow. Three competing 'truths' instead of one canonical source."
    },
    {
      "component": "Patient CSV upload + manual analysis",
      "current_layer": 2,
      "should_be_layer": 2,
      "60_30_10_category": "30-enrichment",
      "lifecycle": "experimental",
      "risk": "Enrichment step is manual (copy-paste CSV) instead of automated (Ingest stage). No validation that CSV was formatted correctly. Risk of PII leakage during manual copy-paste."
    },
    {
      "component": "Claude question + response",
      "current_layer": 2,
      "should_be_layer": 0,
      "60_30_10_category": "10-ai-generation",
      "lifecycle": "canonical",
      "risk": "AI generation is at Workspace level when it should be at Global level (System level). No global rules for what the AI can generate (e.g., 'must never suggest treatment'). Each person invents their own constraints."
    }
  ],
  "risk_flags": [
    {
      "flag": "HIPAA Compliance: Zero Audit Trail",
      "description": "Patient data is processed with no logging of who accessed it, when, or why. HIPAA requires audit trail for all PHI (Protected Health Information) access. HealthTech is non-compliant and faces regulatory fines (up to $100k+ per incident).",
      "severity": "high",
      "category": "compliance",
      "evidence": "Client stated: 'We're not logging who asked what or when. No audit trail.'",
      "recommendation": "Implement Layer 4 immediately: audit trail in runs/ folder (immutable JSON logs). Must log: user ID, timestamp, patient ID, what was asked, what Claude responded, human decision (approve/flag/reject). Do not proceed with patient data analysis until this is in place.",
      "owner": "V (compliance review) + client (implementation)"
    },
    {
      "flag": "HIPAA Compliance: PII in Personal API Keys",
      "description": "Each team member has personal ChatGPT Plus accounts. If a personal account is compromised, patient data in that account is exposed. HIPAA requires org-level access control and no personal accounts for regulated data.",
      "severity": "high",
      "category": "security",
      "evidence": "Client stated: 'We have 3 ChatGPT Plus accounts (personal use, no org).'",
      "recommendation": "Migrate to Claude API with org-level credentials, not personal accounts. Revoke personal API keys. Implement API key rotation (monthly). Use Layer 0 CLAUDE.md to document API access control.",
      "owner": "Client (immediate, before analyzing more patient data)"
    },
    {
      "flag": "Data Isolation: Patient CSVs Stored Ad-Hoc",
      "description": "Patient data (CSV files) is manually uploaded and likely stored in shared folders, email attachments, or personal devices. No encryption at rest. HIPAA requires encryption and access control.",
      "severity": "high",
      "category": "security",
      "evidence": "Client stated: 'We ask Claude questions about patient intake data (CSV files, manually uploaded).'",
      "recommendation": "Implement secure data handling: (1) Patient CSVs stored in encrypted folder (not email/shared drive), (2) Access logged to audit trail, (3) Retention policy enforced (delete after 90 days per HIPAA). Add data_retention_policy to Layer 0 CLAUDE.md.",
      "owner": "Client (IT/security team)"
    },
    {
      "flag": "Prompt Inconsistency: 3 Competing Versions",
      "description": "Three team members have three different patient intake prompts. No way to know which is correct or if they've been tested. Leads to inconsistent patient experience and risk of missing critical intake questions.",
      "severity": "medium",
      "category": "governance",
      "evidence": "Client stated: 'Each person writes different prompts in their own notebook.'",
      "recommendation": "Move all 3 prompts to Layer 3 (Reference). Audit all 3 for completeness and safety (e.g., do they all ask about suicidal ideation?). Declare one canonical version. Version-control in runs/intake_prompts.md with dates and changes. Quick win: consolidate to 1 prompt in week 1.",
      "owner": "Coach (facilitate consolidation)"
    },
    {
      "flag": "No Demo Mode: Real Patient Data in Testing",
      "description": "No separation between development (testing) and production (real patient data). Team likely uses real patient data to test prompts. Risk: accidental patient data leakage, inconsistent results.",
      "severity": "medium",
      "category": "security",
      "evidence": "Client has no mention of demo/test data or staging environment.",
      "recommendation": "Create demo/ folder with synthetic patient intake data (same schema as real data, no real PHI). All prompt testing must use demo data. Real patient data only in production (Layer 4 audit-logged).",
      "owner": "Coach (set up demo data library)"
    },
    {
      "flag": "No Human Review Gate",
      "description": "Patient data flows directly from CSV → Claude → client response with no intermediate human review. Risk: Claude makes unsafe suggestions (e.g., 'patient should increase meds'), client follows them without review.",
      "severity": "high",
      "category": "compliance",
      "evidence": "Client workflow is: 'We ask Claude questions... ' with no mention of review step.",
      "recommendation": "Add Stage 2 (Review) gate in 4-stage pipeline. Before any response goes to patient, a licensed clinician reviews it. Log reviewer decision to audit trail (approve/modify/reject). This is mandatory for HIPAA compliance.",
      "owner": "Client (clinical team) + Coach (design review gate)"
    },
    {
      "flag": "Cost Tracking: No Usage Metrics",
      "description": "No visibility into API costs. Personal ChatGPT Plus accounts hide true cost. If system scales, cost can spiral without warning.",
      "severity": "low",
      "category": "performance",
      "evidence": "No mention of cost tracking in current setup.",
      "recommendation": "Migrate to Claude API with org billing. Log token usage in Stage 3 (audit trail). Track daily cost and alert if >$X. Add cost_budget to Layer 0 CLAUDE.md.",
      "owner": "Client (finance team) + Coach (add cost tracking to audit trail)"
    }
  ],
  "60_30_10_audit": {
    "canonical_current": 10,
    "enrichment_current": 20,
    "ai_generation_current": 70,
    "canonical_target": 60,
    "enrichment_target": 30,
    "ai_generation_target": 10,
    "gap_analysis": "CRITICAL IMBALANCE. HealthTech is over-relying on AI (70%) and under-utilizing canonical knowledge (10%). This is backwards. Canonical content (intake questions, red flag rules, response templates) should be 60% documented reference. Enrichment (patient context, historical data) should be 30%. AI should only generate 10% (final response composition). Current ratio explains why: no shared knowledge base (canonical missing), minimal patient context (enrichment missing), all work delegated to Claude (AI overdose). Fix: build Layer 3 reference (intake Q library, red flag rules, response templates) → rebalance to 60/30/10."
  },
  "quick_wins": [
    {
      "action": "Consolidate 3 patient intake prompts into 1 canonical version. Compare all 3 for completeness; merge into single Layer 3 reference.",
      "expected_outcome": "Team aligned on what to ask every patient. Reduced prompt variation.",
      "effort": "hours",
      "owner": "Coach (facilitate + audit for safety)"
    },
    {
      "action": "Create synthetic patient dataset for demo/ folder (10–20 sample intakes, no real PHI). All prompt testing uses demo data only.",
      "expected_outcome": "Clear separation between dev and production. Safer testing environment.",
      "effort": "days",
      "owner": "Coach (or HealthTech if they have data samples)"
    },
    {
      "action": "Draft Layer 0 CLAUDE.md with system constraints: (1) no PII in logs, (2) AI must not suggest treatment, (3) high-risk flags escalate to clinician, (4) all PHI access logged.",
      "expected_outcome": "Documented rules that all 3 team members follow. Foundation for audit trail design.",
      "effort": "hours",
      "owner": "V (draft) + Coach (refine with team)"
    },
    {
      "action": "Implement basic audit logging: create runs/ folder, log each patient intake to JSON (user, timestamp, patient ID, prompt, response, clinician review decision).",
      "expected_outcome": "HIPAA-compliant audit trail. Can answer 'who accessed patient X and when?'",
      "effort": "days",
      "owner": "Client (technical) + Coach (design schema)"
    },
    {
      "action": "Revoke personal ChatGPT Plus accounts. Migrate to Claude API with org-level API key.",
      "expected_outcome": "Org-level access control. Centralized billing. Better security.",
      "effort": "hours",
      "owner": "Client (IT)"
    }
  ],
  "roadmap": [
    {
      "phase": 1,
      "phase_name": "Compliance Foundation (Weeks 1–2)",
      "target_maturity": 2,
      "actions": [
        "Implement Layer 0 CLAUDE.md (constraints, escalation rules, data retention policy)",
        "Create Layer 3 reference: intake question library (canonical + versioned)",
        "Draft audit trail schema (runs/ folder JSON structure)",
        "Revoke personal API keys; migrate to Claude API with org credentials",
        "Create synthetic demo/ dataset for safe testing"
      ],
      "expected_outcome": "HealthTech has documented rules, centralized prompts, and a security plan. Ready for Phase 2.",
      "effort_estimate": "2 weeks",
      "dependencies": ["V signs off on Layer 0 CLAUDE.md (compliance review)"],
      "go_live_criteria": [
        "Layer 0 and Layer 3 documented and version-controlled",
        "Demo dataset exists and is tested",
        "API key migration complete (no personal accounts in use)"
      ]
    },
    {
      "phase": 2,
      "phase_name": "Staged Pipeline + Human Gates (Weeks 3–6)",
      "target_maturity": 3,
      "actions": [
        "Design 4-stage pipeline: (Stage 0) Load patient CSV safely, (Stage 1) Enrich with clinical context, (Stage 2) Prompt with canonical intake questions, (Stage 3) Human clinician review gate",
        "Implement audit logging: log all PHI access with user, timestamp, decision",
        "Design human review workflow: clinician approves/modifies/rejects AI response before it goes to patient",
        "Test pipeline with demo data (5–10 synthetic patient intakes)",
        "Document escalation rules: what triggers clinician review? (e.g., any suicidal ideation mention)"
      ],
      "expected_outcome": "HIPAA-compliant pipeline. Patient data flows through Stage 0–3 with audit trail and human gates. Zero unreviewed AI responses to patients.",
      "effort_estimate": "4 weeks",
      "dependencies": ["Phase 1 complete", "Clinician availability to define review gates"],
      "go_live_criteria": [
        "4-stage pipeline tested against demo data (100% pass rate)",
        "Audit trail logs all 5 required fields: user, timestamp, patient ID, action, decision",
        "Human review gate operational (clinician signs off on design)",
        "Escalation rules documented in Layer 0 CLAUDE.md"
      ]
    },
    {
      "phase": 3,
      "phase_name": "Governed OS (Weeks 7–12)",
      "target_maturity": 4,
      "actions": [
        "Implement versioning: prompt changes tracked in runs/intake_prompts_[version].md with change log",
        "Set up feedback loop: clinician reviews → identify prompt improvements → test against demo → promote to production",
        "Add monitoring: track # of high-risk flags escalated, # of clinician overrides, patient outcome data (if available)",
        "Document quarterly review cadence: audit rules, prompts, escalation decisions",
        "Train team on audit logging, demo mode, and escalation procedures"
      ],
      "expected_outcome": "Self-healing system. Prompts improve over time based on clinician feedback. Continuous compliance with HIPAA. HealthTech owns the system (V can step back to advisory only).",
      "effort_estimate": "6 weeks",
      "dependencies": ["Phase 2 complete and stable"],
      "go_live_criteria": [
        "Feedback loop operational (clinician → coach → prompt improvement → test → prod)",
        "Quarterly compliance audit scheduled with V",
        "Team trained and autonomous (can modify prompts/escalation rules without coach help)"
      ]
    }
  ],
  "escalations": {
    "escalate_to_v": true,
    "escalation_reasons": [
      "HIPAA compliance is non-negotiable. Current setup (no audit trail, personal API keys, PII in manual uploads) violates HIPAA. V must review Layer 0 CLAUDE.md and approve compliance design before Phase 1 starts.",
      "Human review gate design requires clinical governance. V must facilitate conversation with HealthTech's legal/compliance team to define what clinician must review and how to document it.",
      "Phase 3 (Governed OS) requires SMCR-style audit design. V should help HealthTech set up quarterly reviews and versioning discipline."
    ],
    "v_next_steps": [
      "Schedule 1-hour call with HealthTech: explain ICM layers, current gaps, and phases 1–3. Confirm appetite for 12-week engagement.",
      "Review HealthTech's existing HIPAA policies (data retention, encryption, access control). Make sure Phase 1 Layer 0 CLAUDE.md aligns with their policies.",
      "Draft compliance checklist: what does Phase 1 'done' look like from V's perspective? (audit trail design, escalation rules, demo mode)",
      "Offer Phase 1 only as pilot (2 weeks, $X). If successful, multi-phase engagement (Phases 2–3, longer term)."
    ]
  },
  "compliance_assessment": {
    "regulatory_gaps": [
      "No audit trail (HIPAA violation: cannot prove who accessed patient data and when)",
      "No encryption at rest (HIPAA violation: patient CSVs stored unencrypted)",
      "No organization-level access control (HIPAA violation: personal API keys instead of org credentials)",
      "No data retention policy (HIPAA violation: patient data retention unknown)",
      "No human review gate for clinical decisions (HIPAA violation: AI-generated medical info goes to patient without clinician review)"
    ],
    "audit_trail_readiness": "missing",
    "human_gate_readiness": "missing",
    "data_isolation_readiness": "partial (team knows data is sensitive, but no technical controls in place)",
    "certification_ready": false,
    "certification_reason": "HealthTech cannot go live with current architecture in a HIPAA environment. Must complete Phase 1 (audit trail, API key migration, Layer 0 compliance rules) before processing real patient data. Phase 2 (staged pipeline + human gates) required before responding to patients with any AI-generated clinical guidance."
  },
  "implementation_notes": "This is a high-risk, high-impact engagement. HealthTech is likely processing patient data in violation of HIPAA. Recommend: (1) V leads compliance review before any code changes. (2) Start with Phase 1 only (2-week pilot). If successful, propose Phases 2–3 as separate engagement. (3) Involve HealthTech's compliance/legal team in Phase 1 kickoff to ensure buy-in. (4) Be explicit about HIPAA fines ($100k+) — this is not optional nice-to-have governance, it's regulatory requirement. (5) Demo mode is critical: HealthTech should NOT test with real patient data until Phase 2 human gates are in place. Finally, clinician availability is likely bottleneck (they must review every patient intake). Discuss timeline expectations with clinical lead early."
}
```

---

## VALIDATION

### Output Quality Checks

1. **Layer Audit Completeness**
   - All 5 ICM layers (0–4) assessed
   - Each layer has status (robust/partial/missing)
   - If partial/missing, example issue provided (not vague)
   - FS clients: Layer 4 audit trail assessed for immutability ✓

2. **Component Audit Clarity**
   - Each component mapped to current layer + target layer
   - 60/30/10 category assigned (canonical/enrichment/AI)
   - If current ≠ target, risk articulated (not just "wrong place")
   - Risk explains architectural problem, not just location ✓

3. **Risk Flags Severity Calibrated**
   - Compliance violations (HIPAA, SMCR) = HIGH
   - Security gaps (unencrypted PII) = HIGH
   - Performance/scalability issues = MEDIUM or LOW
   - "Nice-to-have" improvements = LOW
   - Owner assigned (client/coach/V) ✓

4. **Maturity Level Justified**
   - Level 1 (ad-hoc): no governance, no audit trail (example: HealthTech above) ✓
   - Level 2 (structured): documented rules, version control, no pipeline yet
   - Level 3 (staged): 4-stage pipeline with human gates, audit trail
   - Level 4 (governed): versioning, feedback loops, quarterly audits, autonomous team

5. **Quick Wins Realistic**
   - Doable in hours or days (not months)
   - Directly improves compliance/security
   - Unblocks roadmap phases ✓

6. **Roadmap Phases Sequenced**
   - Phase 1 unblocks Phase 2 (dependencies clear)
   - Each phase has go-live criteria (not vague "done")
   - FS clients: compliance sign-off gates included ✓

7. **60/30/10 Gap Analysis Specific**
   - Compares current split to target split
   - Explains WHY the gap exists (canonical missing, AI overdone, etc.)
   - Recommends concrete fix (build Layer 3 reference) ✓

### How to Verify in Practice

**For Coach (using this review):**
- Can you read the layer audit and understand what's wrong? (Yes → valid)
- Does the 60/30/10 gap analysis explain why their system feels chaotic? (Yes → valid)
- Are quick wins actually quick (doable this week)? (Yes → valid)

**For V (reviewing for sign-off):**
- Are compliance gaps correctly flagged for FS/healthcare clients? (Check against HIPAA/SMCR rules)
- Is maturity level honest (not optimistically inflated)? (Compare to past audits; V has seen many)
- Does roadmap timeline align with similar engagements? (Compare to Phase 2 complexity)
- Is escalation reason specific (not generic "needs review")? ✓

---

## USAGE NOTES

- **Run this skill after architecture discovery call.** Client should describe their current setup in detail (tools, prompts, workflows, pain points).
- **Output feeds into roadmap + engagement proposal.** Maturity level, quick wins, and phases become the scope and timeline.
- **Review with V before sharing with client.** Compliance gaps and escalations must be approved; FS clients require SMCR review.
- **Use to design coaching engagement.** Risk flags + quick wins → coaching curriculum (Course 1 for foundations, Course 2 for pipeline design, etc.).
- **Track architecture improvements over time.** Re-run this skill at end of Phase 1, Phase 2, Phase 3 to measure maturity growth and celebrate wins.

---

**Owner:** V | **Last Updated:** 2026-04-17 | **Review by:** 2026-07-17
