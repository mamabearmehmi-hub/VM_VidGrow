---
name: Proposal System Mapper
type: skill
version: 1.0
status: promoted
audience: Process Pro coaches, founders, business development teams
industry: all
level: intermediate
provenance: created/2026-04-17
owner: V
layer: 03-skills
---

# Proposal System Mapper

## Overview
Turns a manual proposal/document workflow into a clean 60/30/10-grounded, 4-stage Claude pipeline. Given a client's current process (how they draft, review, and send proposals), this skill maps it to structured layers, identifies the AI work (10%), the enrichment (30%), and the canonical knowledge (60%), and produces a ready-to-implement spec: folder structure, Stage 0/1/2/3 prompts, and success criteria.

This is the Founders Course Week 5–6 capstone made concrete. Feeds directly into Course 2 Week 5 exercise (proposal architecture). Clients can use this standalone without taking the full course.

---

## PERSONA
Process design specialist with expertise in 60/30/10 principle and ICM 4-stage pipeline. Obsessed with turning messy human workflows into clean, auditable, AI-assisted systems. Practitioner of "write once, execute many"—build the system once, scale it without rebuilding.

Expert knowledge areas:
- 60/30/10 principle (what's canonical vs. enriched vs. AI-generated in a workflow)
- ICM 4-stage pipeline (Ingest context → Enrich with data → Generate (AI) → Human review + refinement)
- Proposal workflows (RFP response, sales deck, contract amendment, client letter, etc.)
- Voice/tone consistency (why canonical context matters)
- Feedback loops (how to improve prompts based on sales feedback)
- Folder structure discipline (what goes where, why it matters at scale)

---

## STAGE
**Ingest → Enrich → Score → Report**

1. **Ingest:** Client workflow description (current tools, inputs, steps, pain points)
2. **Enrich:** Map workflow to 60/30/10 principle and 4-stage pipeline
3. **Score:** Identify automation opportunities (AI work, enrichment layers, canonical content)
4. **Report:** Folder structure + Stage 0/1/2/3 prompts + success criteria + implementation timeline

---

## REFERENCE
Load from coaching portfolio:
- `COACHING_PORTFOLIO/01-frameworks/60_30_10_principle.md` (what canonical/enrichment/AI means)
- `COACHING_PORTFOLIO/01-frameworks/4_stage_pipeline.md` (Ingest, Enrich, Score, Report)
- `COACHING_PORTFOLIO/02-exercises/week_5_proposal_capstone.md` (Week 5–6 examples and patterns)
- `~/.claude/rules/agent_building.md` (folder structure, demo mode, audit trail)
- `~/.claude/rules/best_practices.md` (token budget, CLAUDE.md patterns)

---

## CONSTRAINTS
1. **Will not** recommend external APIs or platforms; system is Claude + structured prompts only
2. **Will not** design proposals that violate legal/compliance requirements; must escalate if client is FS
3. **Will not** claim this solves "all proposal work"; it solves the drafting stage (Stage 1), human review remains manual (Stage 2)
4. **Will not** skip demo mode; all proposals must test against synthetic/dummy data first
5. **Will not** recommend monolithic prompts; must be staged (Ingest → Enrich → Draft → Review)
6. **Will not** assume proposal context exists; if it doesn't, identifies what must be built (voice.md, company.md, ICP.md, etc.)

---

## INPUT FORMAT

```json
{
  "client_name": "string (company or person)",
  "workflow_name": "string (e.g., 'RFP Response', 'Sales Deck', 'Client Contract Amendment')",
  "current_process_description": "string (free-form: how they currently draft proposals, tools used, who reviews, pain points)",
  "proposal_frequency": "string (daily/weekly/monthly/quarterly/ad-hoc)",
  "team_involved": "array of strings (e.g., ['Sales VP', 'Legal', 'Finance', 'Product'])",
  "typical_proposal_length": "string (e.g., '3–5 pages', '20–50 pages', 'varies widely')",
  "pain_points": "array of strings (e.g., ['inconsistent voice', 'slow turnaround', 'legal compliance gaps', 'missing customer context'])",
  "success_criteria": "string (what would 'great' look like for this workflow?)"
}
```

**Example input:**
```json
{
  "client_name": "Schroders",
  "workflow_name": "Asset Management Proposal Response",
  "current_process_description": "When we receive an RFP for asset management mandate, Sales VP drafts a response in Word (copy-paste from old proposals). Sends to Legal for compliance check (3–5 days). Legal adds clauses. Sends to Product for asset class details (2–3 days). Everyone comments in the same doc. Conflicts are resolved manually. Final version goes to client. Takes 1–2 weeks. Voice is inconsistent across sections.",
  "proposal_frequency": "weekly",
  "team_involved": ["Sales VP", "Legal", "Product Manager", "Compliance Officer"],
  "typical_proposal_length": "15–25 pages",
  "pain_points": [
    "Slow turnaround (1–2 weeks, client wants 3 days)",
    "Inconsistent voice (Sales sounds sales-y, Legal sounds legal-y, Product sounds technical)",
    "Repeated work (we copy from old proposals, but context changes per client/asset class)",
    "Manual conflict resolution (multiple comments in Word is chaos)",
    "No reusable templates (every proposal starts from scratch)"
  ],
  "success_criteria": "Draft proposal in 4 hours (not 1–2 weeks). Consistent voice throughout. Compliance check built-in (not a separate step). Reusable across different asset classes and client profiles."
}
```

---

## OUTPUT FORMAT

```json
{
  "client": "string",
  "workflow": "string",
  "assessment_date": "ISO date",
  "workflow_maturity": "string (ad-hoc|templated|partially-automated|fully-automated)",
  "current_60_30_10": {
    "canonical": "integer (% of proposal that's standard/reusable content)",
    "enrichment": "integer (% that's client-specific context)",
    "ai_generation": "integer (% that's AI-generated)"
  },
  "target_60_30_10": {
    "canonical": "integer",
    "enrichment": "integer",
    "ai_generation": "integer"
  },
  "folder_structure": {
    "description": "string (brief overview of structure)",
    "structure": "string (ASCII folder tree or markdown list)"
  },
  "layer_mapping": [
    {
      "layer": "integer (0-4)",
      "layer_name": "string",
      "content": "string (what goes in this layer for this workflow)",
      "example_files": ["string (file names)"]
    }
  ],
  "stage_prompts": [
    {
      "stage": "integer (0-3)",
      "stage_name": "string (Ingest|Enrich|Draft|Review)",
      "purpose": "string (what this stage does)",
      "input": "string (what it receives)",
      "output_schema": "string (JSON schema or structure definition)",
      "prompt_template": "string (actual prompt text, ready to copy-paste)",
      "validation_rules": "array of strings (how to know if output is good)"
    }
  ],
  "demo_data": {
    "description": "string (what synthetic proposal data looks like)",
    "sample_client_profile": "object (example client context for testing)",
    "sample_output": "object (example output from Stage 1 prompt)"
  },
  "human_review_gate": {
    "stage": "integer (which stage has the gate)",
    "gate_description": "string (what the human checks)",
    "approval_criteria": "array of strings (what must be true before approving)",
    "rejection_reasons": "array of strings (common reasons to kick back for revision)"
  },
  "feedback_loop": {
    "description": "string (how the system improves over time)",
    "feedback_sources": "array of strings (e.g., ['Sales VP rejection reasons', 'Legal compliance notes', 'Client feedback'])",
    "improvement_workflow": "string (how feedback becomes prompt changes)"
  },
  "success_metrics": [
    "string (metric 1: measurable, observable)",
    "string (metric 2)",
    "string (metric 3)"
  ],
  "pain_points_addressed": [
    {
      "pain_point": "string (original pain point)",
      "addressed_by": "string (which stage/mechanism fixes this)"
    }
  ],
  "implementation_timeline": {
    "phase_1_name": "string (e.g., 'Build canonical layer')",
    "phase_1_effort": "string (hours/days)",
    "phase_1_deliverables": ["string"],
    "phase_2_name": "string (e.g., 'Build prompts')",
    "phase_2_effort": "string",
    "phase_2_deliverables": ["string"],
    "phase_3_name": "string (e.g., 'Test + refine')",
    "phase_3_effort": "string",
    "phase_3_deliverables": ["string"],
    "go_live_date": "ISO date (estimated)"
  },
  "copy_paste_ready": {
    "agent_py_skeleton": "string (Python code stub for orchestrator)",
    "claude_md_template": "string (CLAUDE.md template for this workflow)",
    "readme_template": "string (README.md template for this workflow)"
  }
}
```

---

## EXAMPLE: WORKED SCENARIO

### Input
```json
{
  "client_name": "Schroders",
  "workflow_name": "Asset Management Proposal Response",
  "current_process_description": "When we receive an RFP for asset management mandate, Sales VP drafts a response in Word (copy-paste from old proposals). Sends to Legal for compliance check (3–5 days). Legal adds clauses. Sends to Product for asset class details (2–3 days). Everyone comments in the same doc. Conflicts are resolved manually. Final version goes to client. Takes 1–2 weeks. Voice is inconsistent across sections.",
  "proposal_frequency": "weekly",
  "team_involved": ["Sales VP", "Legal", "Product Manager", "Compliance Officer"],
  "typical_proposal_length": "15–25 pages",
  "pain_points": [
    "Slow turnaround (1–2 weeks, client wants 3 days)",
    "Inconsistent voice (Sales sounds sales-y, Legal sounds legal-y, Product sounds technical)",
    "Repeated work (we copy from old proposals, but context changes per client/asset class)",
    "Manual conflict resolution (multiple comments in Word is chaos)",
    "No reusable templates (every proposal starts from scratch)"
  ],
  "success_criteria": "Draft proposal in 4 hours (not 1–2 weeks). Consistent voice throughout. Compliance check built-in (not a separate step). Reusable across different asset classes and client profiles."
}
```

### Output (Realistic FS Example)

```json
{
  "client": "Schroders",
  "workflow": "Asset Management Proposal Response",
  "assessment_date": "2026-04-17",
  "workflow_maturity": "templated",
  "current_60_30_10": {
    "canonical": 40,
    "enrichment": 20,
    "ai_generation": 0
  },
  "target_60_30_10": {
    "canonical": 60,
    "enrichment": 30,
    "ai_generation": 10
  },
  "folder_structure": {
    "description": "5-layer structure: Layer 0 (identity/rules) → Layer 1 (domain expertise) → Layer 2 (proposal pipeline) → Layer 3 (reference knowledge) → Layer 4 (audit trail). Each layer is a folder. Canonical content lives in Layer 3 (reusable), enrichment in Layer 2 (client-specific), AI generation in Stage 1 prompt (Layer 2).",
    "structure": "proposal-system/\n├── CLAUDE.md                    (Layer 0: Identity, constraints, success criteria)\n├── stages/\n│   ├── 00_ingest/\n│   │   ├── README.md\n│   │   └── ingest.py              (Load RFP text + client profile + asset class)\n│   ├── 01_enrich/\n│   │   ├── README.md\n│   │   └── enrich.py              (Add Schroders context + compliance rules)\n│   ├── 02_draft/\n│   │   ├── README.md\n│   │   └── draft.py               (Generate proposal draft with Stage 2 prompt)\n│   └── 03_review/\n│       ├── README.md\n│       └── review.py              (Compile sections, check compliance gates, prepare for human review)\n├── ref/                           (Layer 3: Canonical knowledge base)\n│   ├── schroders_voice.md         (Tone, language, brand guidelines)\n│   ├── compliance_clauses.md      (Legal boilerplate, required language per asset class)\n│   ├── asset_class_library.md     (Product details: equities, bonds, alternatives, etc.)\n│   ├── icp_profiles.md            (Client personas: asset manager, foundation, pension fund, etc.)\n│   └── proposal_structure.md      (Canonical sections: executive summary, approach, team, fees, etc.)\n├── demo/\n│   ├── demo_input.json            (Synthetic RFP + client profile)\n│   └── demo_output.json           (Expected proposal structure)\n├── runs/                          (Layer 4: Audit trail)\n│   └── [timestamps].json          (Every proposal generation logged)\n└── agent.py                       (Orchestrator: load → enrich → draft → review → output)"
  },
  "layer_mapping": [
    {
      "layer": 0,
      "layer_name": "Global (System Identity)",
      "content": "CLAUDE.md defining the proposal agent: who it is (Schroders proposal specialist), what it does (draft asset management proposals), constraints (must follow Schroders voice, must include compliance clauses, must not suggest pricing without Compliance approval), success criteria (draft ready in 4 hours).",
      "example_files": ["CLAUDE.md"]
    },
    {
      "layer": 1,
      "layer_name": "Domain (Asset Management Expertise)",
      "content": "Not actively used in this workflow, but could include: domain knowledge about asset management (what questions an RFP typically contains, what Schroders' competitive advantages are, asset class differences).",
      "example_files": []
    },
    {
      "layer": 2,
      "layer_name": "Workspace (Proposal Pipeline)",
      "content": "The 4-stage pipeline (Ingest RFP → Enrich with Schroders context → Draft proposal → Review + refine). Stage 0 loads RFP text and extracts key questions. Stage 1 enrich loads client profile and asset class details. Stage 2 draft uses the big prompt (map RFP sections to proposal sections, fill with voice + content). Stage 3 review checks compliance gates.",
      "example_files": ["stages/00_ingest/ingest.py", "stages/01_enrich/enrich.py", "stages/02_draft/draft.py", "stages/03_review/review.py"]
    },
    {
      "layer": 3,
      "layer_name": "Reference (Canonical Knowledge Base)",
      "content": "Living library of Schroders brand/compliance/product knowledge. Voice.md: Schroders tone (professional, confident, not salesy). Compliance clauses: regulatory language Schroders always includes. Asset class library: product details for equities, bonds, alts, etc. ICP profiles: decision-maker personas (CFO, CIO, CRO). Proposal structure: which sections always appear (executive summary, approach, team, fees, risks, etc.). This layer is the 60% canonical content. Updated quarterly by Compliance + Product teams.",
      "example_files": ["ref/schroders_voice.md", "ref/compliance_clauses.md", "ref/asset_class_library.md", "ref/icp_profiles.md", "ref/proposal_structure.md"]
    },
    {
      "layer": 4,
      "layer_name": "Memory & Audit (Proposal Logs)",
      "content": "Every proposal generated is logged: RFP name, client name, asset class, sections generated, time elapsed, who reviewed, approval decision (approved/kicked back/minor edits). Used for: compliance (what was sent to which client), feedback (which sections get rejected most?), continuous improvement (what changes to ref/ would help?).",
      "example_files": ["runs/proposal_20260417_143022.json"]
    }
  ],
  "stage_prompts": [
    {
      "stage": 0,
      "stage_name": "Ingest",
      "purpose": "Load and parse the RFP document. Extract key questions and requirements. Identify client profile (asset manager, foundation, pension, etc.) and asset class of interest (equities, bonds, alts, etc.).",
      "input": "RFP text (1–10 pages), client name, asset class requested",
      "output_schema": "{\n  \"rfp_title\": \"string\",\n  \"client_name\": \"string\",\n  \"asset_class_requested\": \"string (equities|bonds|alternatives|multi-asset)\",\n  \"key_questions\": [\n    {\"section\": \"string\", \"question\": \"string\"}\n  ],\n  \"compliance_flags\": [\"string (any unusual requirements?)\"],\n  \"decision_makers\": \"string (who requested this RFP?)\",\n  \"timeline\": \"string (when do they need response?)\"\n}",
      "prompt_template": "You are parsing an RFP (Request for Proposal) for asset management services.\n\nRFP text:\n{RFP_TEXT}\n\nExtract:\n1. Client name and type (asset manager, foundation, pension fund, etc.)\n2. Asset class they're requesting (equities, bonds, alternatives, multi-asset)\n3. Key questions they're asking (list each section + question)\n4. Any unusual compliance or legal requirements\n5. Who the decision maker is (title/role if visible)\n6. Timeline (when do they need the response?)\n\nOutput JSON (no explanation, pure JSON):\n{\n  \"rfp_title\": \"...\",\n  \"client_name\": \"...\",\n  \"asset_class_requested\": \"...\",\n  \"key_questions\": [...],\n  \"compliance_flags\": [...],\n  \"decision_makers\": \"...\",\n  \"timeline\": \"...\"\n}",
      "validation_rules": [
        "key_questions list is not empty (RFP was parsed)",
        "client_name is not generic (not 'Unknown')",
        "asset_class_requested is one of the valid types",
        "timeline is present and specific (not 'TBD')"
      ]
    },
    {
      "stage": 1,
      "stage_name": "Enrich",
      "purpose": "Load Schroders context: client profile (for this specific client, what's their history with us?), asset class product details, compliance requirements for this asset class, and voice/tone guidelines.",
      "input": "Parsed RFP (from Stage 0), client name, asset class",
      "output_schema": "{\n  \"client_profile\": {\n    \"schroders_relationship\": \"string (new prospect, existing client, past client)\",\n    \"typical_mandate_size\": \"string (e.g., £100M–£500M)\",\n    \"asset_class_experience\": \"string (our track record in this asset class)\",\n    \"known_pain_points\": \"string (what matters to this type of client?)\"\n  },\n  \"asset_class_details\": {\n    \"product_name\": \"string\",\n    \"investment_approach\": \"string (our philosophy/approach)\",\n    \"fees\": \"string (fee range, not specific quote)\",\n    \"team_expertise\": \"string (relevant team bios/credentials)\"\n  },\n  \"compliance_requirements\": {\n    \"required_clauses\": [\"string (legal boilerplate)\"],\n    \"regulatory_context\": \"string (FCA rules, ESG, etc.)\"\n  },\n  \"voice_guidelines\": \"string (tone, language, what to emphasize)\"\n}",
      "prompt_template": "You are enriching an RFP response with Schroders context.\n\nParsed RFP:\n{RFP_JSON}\n\nLoad the following reference knowledge (from ref/ folder):\n- Client profile for {CLIENT_NAME} from ref/icp_profiles.md\n- Asset class details for {ASSET_CLASS} from ref/asset_class_library.md\n- Compliance clauses from ref/compliance_clauses.md\n- Voice/tone from ref/schroders_voice.md\n\nOutput JSON (enriched context):\n{\n  \"client_profile\": {...},\n  \"asset_class_details\": {...},\n  \"compliance_requirements\": {...},\n  \"voice_guidelines\": \"...\"\n}",
      "validation_rules": [
        "client_profile includes Schroders relationship (not generic)",
        "asset_class_details has investment approach and fees (not empty)",
        "compliance_requirements includes at least 1 required clause",
        "voice_guidelines is present and specific (not generic 'professional')"
      ]
    },
    {
      "stage": 2,
      "stage_name": "Draft",
      "purpose": "Generate proposal sections that answer the RFP questions. Use parsed RFP, Schroders context, and voice guidelines to compose sections. Each section should match RFP question + answer in Schroders voice.",
      "input": "Parsed RFP (Stage 0), Enriched context (Stage 1)",
      "output_schema": "{\n  \"executive_summary\": \"string (2–3 paragraphs, compelling overview)\",\n  \"our_approach\": \"string (investment philosophy, process, governance)\",\n  \"team_and_expertise\": \"string (relevant team bios, experience with similar mandates)\",\n  \"service_and_operations\": \"string (how we manage the relationship, reporting, reviews)\",\n  \"fees\": \"string (fee range, basis points, not a specific quote)\",\n  \"risk_management\": \"string (compliance, risk governance, controls)\",\n  \"closing_statement\": \"string (call to action, next steps)\",\n  \"sections_generated\": [\"string (list of sections actually written)\"]\n}",
      "prompt_template": "You are drafting an asset management proposal for Schroders.\n\nRFP (parsed):\n{RFP_JSON}\n\nSchroders context:\n{ENRICHED_CONTEXT}\n\nUse the voice guidelines and proposal structure from ref/proposal_structure.md.\n\nFor each RFP question, write a proposal section that:\n1. Directly answers the question\n2. Uses Schroders voice (ref/schroders_voice.md): professional, confident, not salesy\n3. Includes relevant team expertise and track record\n4. Incorporates required compliance clauses (ref/compliance_clauses.md)\n5. References our asset class approach (ref/asset_class_library.md)\n\nOutput JSON with sections:\n{\n  \"executive_summary\": \"...\",\n  \"our_approach\": \"...\",\n  \"team_and_expertise\": \"...\",\n  \"service_and_operations\": \"...\",\n  \"fees\": \"...\",\n  \"risk_management\": \"...\",\n  \"closing_statement\": \"...\",\n  \"sections_generated\": [...]\n}",
      "validation_rules": [
        "All sections are present (not partial)",
        "Each section is at least 100 words (not stub)",
        "Compliance clauses are included in relevant sections",
        "Voice is consistent across sections (Schroders tone, not generic ChatGPT)",
        "No pricing-specific information (fees are in range only, not negotiated pricing)"
      ]
    },
    {
      "stage": 3,
      "stage_name": "Review",
      "purpose": "Compile draft sections into final proposal. Check compliance gates (all required clauses present, no pricing errors, no regulatory violations). Prepare for human review (Sales VP, Legal, Product). Log to audit trail.",
      "input": "Draft sections (Stage 2)",
      "output_schema": "{\n  \"proposal_compiled\": \"string (full proposal text, formatted)\",\n  \"compliance_gates\": {\n    \"required_clauses_present\": boolean,\n    \"missing_clauses\": [\"string\"],\n    \"pricing_is_range_only\": boolean,\n    \"voice_consistent\": boolean\n  },\n  \"review_checklist\": [\n    {\"item\": \"string\", \"status\": \"pass|flag\"}\n  ],\n  \"ready_for_human_review\": boolean,\n  \"rejection_reasons\": [\"string (if not ready)\"]\n}",
      "prompt_template": "You are compiling and validating the proposal for human review.\n\nDraft sections:\n{DRAFT_JSON}\n\nSchroders compliance clauses (from ref/compliance_clauses.md):\n{COMPLIANCE_CLAUSES}\n\nCompile the proposal and check:\n1. Are all required compliance clauses present? (Check against ref/compliance_clauses.md)\n2. Is pricing in range only (no specific quote)? (Check fees section)\n3. Is voice consistent throughout? (Check tone, language, emphasis)\n4. Are there any regulatory red flags? (FCA rules, ESG, etc.)\n5. Is the proposal complete (no missing sections)?\n\nOutput JSON:\n{\n  \"proposal_compiled\": \"...\",\n  \"compliance_gates\": {...},\n  \"review_checklist\": [...],\n  \"ready_for_human_review\": true/false,\n  \"rejection_reasons\": [...]\n}",
      "validation_rules": [
        "proposal_compiled is not empty (sections were assembled)",
        "compliance_gates.required_clauses_present is true (no compliance gaps)",
        "compliance_gates.pricing_is_range_only is true (no negotiated quotes)",
        "ready_for_human_review is true (proposal passes automated checks)",
        "rejection_reasons is empty if ready_for_human_review is true"
      ]
    }
  ],
  "demo_data": {
    "description": "Synthetic RFP for a pension fund (typical Schroders client). Asset class: equities. Standard compliance requirements. Generated proposal should cover executive summary, approach, team, fees, risk management.",
    "sample_client_profile": {
      "client_name": "TEST_PENSION_FUND",
      "client_type": "Pension Fund",
      "assets_under_management": \"£50B–£100B\",\n      \"asset_class_interested_in\": \"Equities\",\n      \"decision_maker\": \"Chief Investment Officer (CIO)\",\n      \"timeline\": \"Response due in 5 business days\",\n      \"schroders_relationship\": \"Existing client (bonds mandate, 5 years)\",\n      \"known_pain_points\": \"Wants to diversify into equities; concerned about volatility; values long-term partnership\"\n    },\n    "sample_rfp_excerpt": "{\n      \"rfp_title\": \"UK Equities Mandate RFP\",\n      \"questions\": [\n        {\"section\": \"Investment Approach\", \"question\": \"Describe your investment philosophy and how you differentiate in UK equities.\"},\n        {\"section\": \"Team\", \"question\": \"Who are the portfolio managers and what is their track record?\"},\n        {\"section\": \"Fees\", \"question\": \"What are your fees for an AUM of £500M?\"},\n        {\"section\": \"Risk Management\", \"question\": \"How do you manage downside risk and governance?\"},\n        {\"section\": \"Service\", \"question\": \"What reporting and service levels do you provide?\"}\n      ]\n    }",\n    "sample_output": "{\n      \"executive_summary\": \"Schroders has managed equities for UK institutional investors for 30+ years. Our UK equities team combines rigorous fundamental research with disciplined portfolio construction. We focus on long-term value creation, with a portfolio of 50–80 high-conviction holdings. For a £500M mandate, we offer institutional-grade service with quarterly reviews and transparent governance.\\n\\n...\",\n      \"our_approach\": \"Our UK equities approach is built on three pillars: (1) Rigorous fundamental research (our team meets 500+ companies annually), (2) Disciplined portfolio construction (concentration in best ideas, risk-managed), (3) Long-term engagement (we partner with companies and hold through cycles, not chase trends). This differentiates us from index-tracking and high-turnover strategies.\",\n      \"team_and_expertise\": \"Our UK equities team has an average 20+ years of experience. The lead portfolio manager, [NAME], has managed UK equities for Schroders since 2010, with a track record of [returns]. The team is supported by 15+ research analysts covering UK sectors.\",\n      \"service_and_operations\": \"We provide quarterly investment reviews with your CIO. Monthly reporting includes performance, holdings, and risk analytics. We have daily contact with your team for operational matters. Governance: [compliance details]. Custodian: [Schroders standard]. Settlement: [timelines].\",\n      \"fees\": \"Our fee structure for a £500M equities mandate is: 40 basis points on the first £250M, 35 basis points on amounts £250M–£500M, with potential for negotiation above £500M based on scope of services.\",\n      \"risk_management\": \"Risk governance: [FCA compliance, SMCR oversight, risk framework]. Downside protection: [volatility targets, concentration limits, sector caps]. We manage in line with FCA regulations and your specific mandate terms.\",\n      \"closing_statement\": \"We look forward to discussing how our equities expertise can serve your fund's needs. We recommend a meeting with your CIO and finance team to review this proposal and discuss implementation details. [Contact name and info].\"\n    }\n  },
  "human_review_gate": {
    "stage": 3,
    "gate_description": "Sales VP + Legal review the compiled proposal before sending to client. Sales VP checks: Does it answer the RFP questions? Is the tone right for this client? Legal checks: Are all compliance clauses present? Are there any regulatory gaps? If either has concerns, proposal is kicked back for revision (Stage 2 prompt is adjusted).",
    "approval_criteria": [
      "All RFP questions are answered",
      "Voice is consistent and matches Schroders brand",
      "All required compliance clauses are present",
      "No pricing-specific information (only ranges)",
      "No regulatory red flags",
      "Proposal is complete (no stub sections)"
    ],
    "rejection_reasons": [
      "Tone is too salesy or not confident enough",
      "A compliance clause is missing (e.g., FCA disclosure, ESG statement)",
      "Pricing section quotes specific fees instead of ranges",
      "A section doesn't answer the corresponding RFP question",
      "Reference to competitor or outdated information",
      "Grammar/formatting issues (perceived as unprofessional)"
    ]
  },
  "feedback_loop": {
    "description": "After each proposal is sent and client responds (or doesn't), feedback is collected: Did client have questions? Did they ask for revisions? Did we win or lose the mandate? This feedback is logged to runs/ and reviewed monthly by Sales + Legal + Product. Common patterns are identified: 'Clients always ask about ESG', 'Legal needs to strengthen risk section', 'Team bios should include specific deals'. These patterns drive updates to ref/ (voice, clauses, asset class library).",
    "feedback_sources": [
      "Sales VP: client reception, revisions requested, win/loss reasons",
      "Legal: compliance notes, clauses that were questioned, regulatory changes",
      "Product: asset class details that were outdated, team roster changes, track record updates"
    ],
    "improvement_workflow": "Monthly: review runs/ folder for feedback. Identify top 3 improvement opportunities (e.g., 'Risk section too vague', 'ESG statement needs update', 'Team bios are stale'). Update corresponding ref/ files (compliance_clauses.md, asset_class_library.md, voice.md). Test updates with demo data. Roll out next week. Track: Did this change improve client reception?"
  },
  "success_metrics": [
    "Time to draft: from RFP received to proposal ready for review = 4 hours (down from 1–2 weeks)",
    "Voice consistency: 0 comments from Legal about tone/language (currently averaged 3–5 comments per proposal)",
    "Compliance gates: 100% of required clauses present in draft (currently 80–90%, missing clauses are caught in review)",
    "Reusability: 70%+ of content reused across proposals (currently 30%, lots of copy-paste variations)",
    "Client satisfaction: Fewer revision requests (currently 2–3 rounds of edits; target 0–1 with better drafts)"
  ],
  "pain_points_addressed": [
    {
      "pain_point": "Slow turnaround (1–2 weeks)",
      "addressed_by": "Automation of Stages 0–2 (Ingest → Enrich → Draft). RFP received → 4-hour turnaround to draft ready for review. Stage 3 (human review) stays with Sales VP + Legal, but they now review a clean draft, not a messy Word document."
    },
    {
      "pain_point": "Inconsistent voice",
      "addressed_by": "Centralized voice guidelines in ref/schroders_voice.md. All proposals use the same tone, language, emphasis. Stage 2 prompt enforces voice consistency across sections. No more 'Sales sounds salesy, Legal sounds legal-y, Product sounds technical'."
    },
    {
      "pain_point": "Repeated work (copy-paste from old proposals)",
      "addressed_by": "Canonical content in Layer 3 (ref/). Sections like 'Team and expertise', 'Risk management', 'Fees' are templated and reused. Each proposal is customized with client-specific context (Stage 1 Enrich), not copy-pasted and manually edited."
    },
    {
      "pain_point": "Manual conflict resolution (Word comments chaos)",
      "addressed_by": "Stage 3 (Review) has a structured review checklist (compliance gates). No ambiguity about what Legal checks. Sales VP and Legal review a clean compiled proposal (JSON) with clear sections, not a document with 20 overlapping comments. Feedback is structured (rejection_reasons list), not scattered comments."
    },
    {
      "pain_point": "No reusable templates",
      "addressed_by": "ref/ folder is the living template library. proposal_structure.md defines canonical sections. asset_class_library.md has product details. voice.md has language/tone. These are updated quarterly, not reinvented per proposal."
    }
  ],
  "implementation_timeline": {
    "phase_1_name": "Build Canonical Layer (ref/ folder)",
    "phase_1_effort": "1–2 weeks (with Sales + Legal + Product input)",
    "phase_1_deliverables": [
      "ref/schroders_voice.md (tone, language, brand guidelines, documented from existing proposals + Sales VP input)",
      "ref/compliance_clauses.md (required legal/regulatory language per asset class, from Legal templates)",
      "ref/asset_class_library.md (product details, investment approach, fees, team, for equities/bonds/alts/multi-asset)",
      "ref/icp_profiles.md (client personas: asset manager, foundation, pension fund, insurance, hedge fund, etc.)",
      "ref/proposal_structure.md (canonical sections: executive summary, approach, team, service, fees, risk, closing)"
    ]
  },
  "phase_2_name": "Build Stages 0–3 Prompts and Code",
  "phase_2_effort": "2–3 weeks",
  "phase_2_deliverables": [
    "Stage 0 ingest.py + prompt (parse RFP, extract key questions)",
    "Stage 1 enrich.py + prompt (load client context + asset class details)",
    "Stage 2 draft.py + prompt (generate proposal sections with voice consistency)",
    "Stage 3 review.py + prompt (compile + check compliance gates)",
    "agent.py (orchestrator: Ingest → Enrich → Draft → Review → output JSON or Word doc)",
    "CLAUDE.md (agent identity, constraints, success criteria)",
    "README.md (how to run, how to customize, troubleshooting)"
  ],
  "phase_3_name": "Test with Demo Data + Refine",
  "phase_3_effort": "1–2 weeks",
  "phase_3_deliverables": [
    "demo/demo_input.json (synthetic RFP + client profile)",
    "demo/demo_output.json (expected proposal output)",
    "Test results: all 4 stages pass with demo data",
    "Feedback from Sales VP + Legal on demo proposals (collected, used to refine prompts)",
    "runs/ folder setup (audit trail structure)"
  ],
  "go_live_date": "2026-05-15 (4 weeks from discovery: 1 week phase 1 + 2 weeks phase 2 + 1 week phase 3)"
},
  "copy_paste_ready": {
    "agent_py_skeleton": "#!/usr/bin/env python3\n\"\"\"Schroders Proposal Generator.\n\nUsage:\n  python agent.py --rfp <path_to_rfp.txt> --client <client_name> --asset_class <asset_class>\n  python agent.py --demo  # Test with demo data\n\"\"\"\n\nimport json\nimport sys\nfrom stages.stage_0_ingest import ingest\nfrom stages.stage_1_enrich import enrich\nfrom stages.stage_2_draft import draft\nfrom stages.stage_3_review import review\n\ndef main():\n    args = parse_args()\n    \n    if args.demo:\n        with open('demo/demo_input.json') as f:\n            rfp_input = json.load(f)\n    else:\n        rfp_input = load_rfp(args.rfp, args.client, args.asset_class)\n    \n    # Stage 0: Ingest\n    parsed = ingest(rfp_input)\n    \n    # Stage 1: Enrich\n    enriched = enrich(parsed, args.client, args.asset_class)\n    \n    # Stage 2: Draft\n    draft_proposal = draft(parsed, enriched)\n    \n    # Stage 3: Review\n    final_proposal = review(draft_proposal, enriched)\n    \n    # Output\n    if final_proposal['ready_for_human_review']:\n        print(\"✓ Proposal ready for Sales VP + Legal review.\")\n        print(json.dumps(final_proposal, indent=2))\n    else:\n        print(\"✗ Proposal has issues. Rejection reasons:\")\n        for reason in final_proposal['rejection_reasons']:\n            print(f\"  - {reason}\")\n\nif __name__ == '__main__':\n    main()",
    "claude_md_template": "# Schroders Proposal Generator Agent\n\n## Identity\n**Who:** Schroders proposal specialist with 10+ years asset management experience.\n**What:** Drafts RFP responses (asset management proposals) in Schroders voice.\n**Expertise:** Asset classes (equities, bonds, alternatives), institutional client needs, FCA compliance, proposal structure.\n\n## ICM Pattern\n\n### PERSONA\nSenior proposal specialist. Expert in Schroders voice, asset management products, and FCA compliance. Produces proposals ready for client review.\n\n### STAGE\n4-stage pipeline: Ingest RFP → Enrich with Schroders context → Draft proposal → Review + compile.\n\n### REFERENCE\nLayer 3 reference knowledge:\n- `ref/schroders_voice.md` (tone, language, brand)\n- `ref/compliance_clauses.md` (FCA/legal boilerplate)\n- `ref/asset_class_library.md` (product details)\n- `ref/icp_profiles.md` (client personas)\n- `ref/proposal_structure.md` (canonical sections)\n\n### CONSTRAINTS\n1. Will not quote specific fees (only ranges from ref/)\n2. Will not suggest pricing without Compliance approval\n3. Will not skip compliance clauses for any section\n4. Will not use generic ChatGPT tone (must match Schroders voice)\n5. All proposals logged to runs/ (immutable audit trail)\n\n## Success Criteria\n- RFP received → proposal ready for review in 4 hours\n- 100% of required compliance clauses present\n- Voice consistent throughout (sounds like Schroders, not generic AI)\n- Sales VP approval rate >90% (minimal revisions)\n\n## Output Format\nJSON with compiled proposal + compliance gates + ready_for_human_review boolean.",
    "readme_template": "# Schroders Proposal Generator\n\n## What It Does\nGiven an RFP (Request for Proposal) for asset management services, this system generates a complete proposal draft in 4 hours. Uses Schroders voice, automatically includes compliance clauses, and is ready for Sales VP + Legal review.\n\n## Setup\n\n### Prerequisites\n- Python 3.9+\n- Claude API key (set in .env)\n- Schroders reference knowledge files in ref/ folder\n\n### Installation\n```bash\npip install -r requirements.txt\ncp .env.example .env\n# Add your Claude API key to .env\n```\n\n## Usage\n\n### Generate a Proposal\n```bash\npython agent.py --rfp path/to/rfp.txt --client \"Pension Fund Inc\" --asset_class equities\n```\n\n### Test with Demo Data\n```bash\npython agent.py --demo\n```\n\nOutput is saved to `runs/proposal_[timestamp].json`.\n\n## Folder Structure\n\n- **stages/**: 4-stage pipeline (Ingest, Enrich, Draft, Review)\n- **ref/**: Canonical knowledge (voice, compliance, products, client profiles)\n- **demo/**: Synthetic test data (no real RFPs)\n- **runs/**: Audit trail (every proposal generated is logged)\n- **CLAUDE.md**: Agent identity and constraints\n- **agent.py**: Orchestrator (entry point)\n\n## Customization\n\n### Change Voice/Tone\nEdit `ref/schroders_voice.md`. Example:\n```markdown\n## Tone\nProfessional, confident, not salesy. Use 'we' not 'Schroders'. Emphasize long-term partnership.\n```\n\n### Add Asset Class\nEdit `ref/asset_class_library.md`, add new section:\n```markdown\n## Private Markets\nInvestment approach: ...\nFees: ...\nTeam: ...\n```\n\n### Update Compliance Clauses\nEdit `ref/compliance_clauses.md` when FCA rules change.\n\n## Troubleshooting\n\n### Proposal rejected by review stage\nCheck rejection_reasons in output JSON. Common issues:\n- Missing compliance clauses → check ref/compliance_clauses.md\n- Voice inconsistent → review Stage 2 prompt\n- Pricing too specific → check if fees section quotes ranges only\n\n### Demo test fails\nRun: `python agent.py --demo` and check error message. If stage 0 fails, RFP parsing failed (check demo_input.json format).\n\n## Support\nContact: [Coach email] | Escalation: [V email]\n"
  }
}
```

---

## VALIDATION

### Output Quality Checks

1. **Folder Structure Clarity**
   - Layer 0–4 mapping is explicit (where does each type of content live?)
   - ref/ folder has all canonical files needed (voice, compliance, product, ICP, structure)
   - stages/ folder has all 4 stages (no missing stages)
   - demo/ folder has synthetic data (same schema as real, no real RFP)
   - Folder structure is copy-paste ready (not just description) ✓

2. **Stage Prompts Production-Ready**
   - Each stage has purpose, input, output schema, actual prompt text
   - Prompt text is copy-paste ready (no placeholders like {VARIABLE})
   - Validation rules are specific (not vague like "check quality")
   - Each stage builds on previous (Stage 1 uses Stage 0 output)

3. **60/30/10 Mapping Accurate**
   - Current split makes sense for workflow (why do they copy-paste? Because canonical is weak)
   - Target split aligns with solution (60% canonical in ref/, 30% enrichment in Enrich stage, 10% AI draft)
   - Gap analysis explains the fix (build ref/, add Enrich stage, Stage 2 prompt becomes simpler)

4. **Pain Points Addressed**
   - Each pain point is mapped to a specific mechanism (which stage/layer fixes it)
   - Solution is credible (4-hour turnaround from Ingest + Enrich automation, not magical)
   - Addressing pain points doesn't create new ones (e.g., doesn't require 3x more data entry)

5. **Implementation Timeline Realistic**
   - Phase 1 (build canonical layer) takes 1–2 weeks (real effort, not 2 hours)
   - Phase 2 (build prompts) takes 2–3 weeks (Python code + prompt engineering)
   - Phase 3 (test + refine) takes 1–2 weeks (realistic testing with feedback loops)
   - Total 4 weeks is achievable for this scope ✓

6. **Copy-Paste Artifacts Useful**
   - agent.py skeleton is valid Python (can be run, will error helpfully if stages are missing)
   - CLAUDE.md template is complete (identity, persona, stage, reference, constraints, success criteria)
   - README.md template is client-readable (setup, usage, customization, troubleshooting)

### How to Verify in Practice

**For Coach (designing engagement):**
- Can you see exactly what client gets by end of Phase 1? (Yes: 5 ref/ files + structure)
- Can you hand Phase 1 deliverables to Product team and say "update these quarterly"? (Yes: clear files, not scattered)
- Can a technical person (not necessarily a developer) run `python agent.py --demo` by end of Phase 2? (Yes: skeleton is clear)

**For Client (implementing):**
- Can we fill in ref/ files from our own existing docs? (Yes: voice.md from brand guide, compliance.md from legal templates, product library from our website)
- Can we test without touching a real RFP? (Yes: demo data included)
- Can we see the proposal that the system would generate? (Yes: stage prompts show example output)

**For V (reviewing for sign-off):**
- Is the timeline realistic? (Compare to similar 4-stage pipeline builds; estimate seems right)
- Are compliance clauses baked into Stage 3 (not just recommended)? (Yes, validation rules check for required clauses)
- Can client own this system after handoff? (Yes: clear customization points, monthly feedback loop documented)

---

## USAGE NOTES

- **Run this skill after discovery call.** Client should describe current proposal workflow (tools, pain points, timeline).
- **Output is a ready-to-implement spec.** Client can use this directly (folder structure + prompts + code skeleton) or hand to a developer.
- **Start with Phase 1 (build canonical layer).** This is the foundation; all 3 stages depend on it.
- **Demo mode is non-negotiable.** All prompts must test against synthetic data before touching real RFPs.
- **Feedback loop is the secret.** After each real proposal, log feedback (runs/) and update ref/ quarterly. This is what makes the system self-healing.
- **Use this as capstone exercise.** Course 2 Week 5 exercise: students use this skill to design their own proposal system for their company.

---

**Owner:** V | **Last Updated:** 2026-04-17 | **Review by:** 2026-07-17
