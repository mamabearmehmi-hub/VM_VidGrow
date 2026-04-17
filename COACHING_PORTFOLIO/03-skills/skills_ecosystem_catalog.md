---
name: Skills Ecosystem Catalog — Top Skills by Domain
type: reference
version: 1.0.0
status: canonical
audience: [All Practitioners, Coaches, Founders, Engineers, Creators]
industry: [all]
level: [beginner, intermediate, advanced]
provenance: Process Pro / Community Synthesis (V, 2026)
prerequisites: [skill_claude_skills_framework.md]
success_metrics: "Practitioner selects correct skill for task without trial-and-error. Install time <5 min."
tags: [skills-discovery, ecosystem, catalog, productivity, engineering, gtm, content, creators]
owner: V
created: 2026-04-17
updated: 2026-04-17
review_by: 2026-07-17
source_repos: [obra/superpowers, anthropics/skills, community, gtm-stack]
---

# Skills Ecosystem Catalog — Top Skills by Domain

**Purpose:** Reference guide for selecting and installing Claude Agent Skills. Covers three primary practitioner domains with top-10 picks per domain and verified top-5 per category with documented ROI.

**Key insight:** Modular skills use 30–50 tokens until loaded. Encode expertise once; reuse across Claude Code, Claude.ai, API.

**Before installing:** Run `/skills` or check available system tools. Most environments ship 100+ skills pre-loaded. Build only if genuine gap.

---

## Domain 1: Creators & Content Generation

Focus: brand consistency, asset repurposing, visual prototyping.

| # | Skill | Function |
|---|-------|----------|
| 1 | **Brand Voice** | Encodes tone and messaging principles. Eliminates generic AI output. |
| 2 | **Content Atomisation** | Repurposes long-form content into platform-specific formats. |
| 3 | **Lead Magnets** | Structures creation of high-value downloadable resources. |
| 4 | **Brand Guidelines** | Enforces word choice and visual consistency across all outputs. |
| 5 | **Canvas Design** | Creates mockups and graphics via Claude Canvas. |
| 6 | **Algorithmic Art** | Generates procedural visuals through code (p5.js). |
| 7 | **PDF/Docx Processing** | Extracts and edits structured data from content drafts. |
| 8 | **Video Editing Helper** | ffmpeg commands and media processing assistance. |
| 9 | **Research Assistant** | Synthesizes multiple sources for content production. |
| 10 | **Technical Writing** | Formats clear documentation following industry standards. |

---

## Domain 2: Corporate & Strategic (CEO / GTM)

Focus: decision support automation, operational hygiene, market intelligence.

| # | Skill | Function |
|---|-------|----------|
| 1 | **Ideal Customer Profile (ICP)** | Captures audience details for tailored outputs. Persistent context. |
| 2 | **Competitive Analysis** | Structures intelligence gathering on market rivals. |
| 3 | **Strategic Planning** | Generates long-term roadmaps and scenario models. |
| 4 | **Financial Analysis** | Builds models, analyzes equity/cap tables. |
| 5 | **RevOps Audit** | Regular CRM hygiene audits. Flags stale deals, data gaps. |
| 6 | **Contract Intelligence** | Summarizes legal agreements, flags risks and obligations. |
| 7 | **Marketing Strategy** | GTM orchestration workflow chains. |
| 8 | **Executive Assistant** | Google Workspace integration via MCP. |
| 9 | **Sales Enablement** | Meeting briefs and post-call follow-ups from context. |
| 10 | **Board/Investor Updates** | Drafts high-level reports from raw business data. |

---

## Domain 3: Software Engineering & App Building

Focus: code quality, systematic processes, rapid delivery.

| # | Skill | Function |
|---|-------|----------|
| 1 | **Test-Driven Development (TDD)** | RED→GREEN→REFACTOR cycle enforcement. |
| 2 | **Systematic Debugging** | 4-phase root cause analysis: reproduce → isolate → identify → verify. |
| 3 | **Writing Plans** | Forces architectural planning before implementation begins. |
| 4 | **Git Worktrees** | Parallel feature branches without context switching. |
| 5 | **MCP Builder** | Builds custom tool integrations (Model Context Protocol). |
| 6 | **Artifacts Builder** | Rapid React/Tailwind prototyping. |
| 7 | **Subagent-Driven Development** | Orchestrates parallel tasks for complex refactors. |
| 8 | **Requesting Code Review** | Formatted diffs and PR descriptions for team collaboration. |
| 9 | **Legacy Modernization** | Systematic migration between frameworks. |
| 10 | **API Development** | RESTful patterns with automated documentation. |

---

## Top 5 Verified Skills by Category (Documented ROI)

| Skill | Source Repo | Why It Works | Use Case | Domain |
|-------|-------------|--------------|----------|--------|
| test-driven-development | `obra/superpowers` | 2-3x quality boost — AI verifies own work | Code Quality | Engineering |
| systematic-debugging | `obra/superpowers` | 10x faster bug resolution — 4-phase RCA | Issue Resolution | Engineering |
| using-git-worktrees | `obra/superpowers` | Parallel features without context loss | Branch Management | Engineering |
| writing-plans | `obra/superpowers` | Prevents premature implementation | Project Strategy | Engineering |
| requesting-review | `obra/superpowers` | Pre-review prep with clear PR descriptions | Team Collaboration | Engineering |
| mcp-builder | `anthropics/skills` | Build high-quality MCP servers | Tool Integration | App Building |
| artifacts-builder | `anthropics/skills` | React prototypes with Tailwind/shadcn/ui | Visual Prototyping | App Building |
| skill-creator | `anthropics/skills` | Methods for building custom skills | Meta Automation | App Building |
| api-development | Community | RESTful patterns + Swagger generation | Backend Services | App Building |
| executing-plans | `obra/superpowers` | Batch execution with checkpoints | Large Refactors | App Building |
| webapp-testing | `anthropics/skills` | Playwright UI verification | UI Verification | UX & Testing |
| root-cause-tracing | `obra/superpowers` | Cascading failure investigation | Quality Assurance | UX & Testing |
| verify-before-finish | `obra/superpowers` | Validates fixes against criteria | Final QA | UX & Testing |
| condition-waiting | `obra/superpowers` | Async patterns — prevents flaky tests | Async Reliability | UX & Testing |
| security-review | Community | Vulnerability scanning + compliance | Security Audits | UX & Testing |
| brand-voice | GTM Stack | Matches brand tone, not generic AI | Creative Writing | Content |
| brand-guidelines | Community | Consistency across all channels | Editorial Standards | Content |
| content-atomisation | GTM Stack | One asset → multi-platform micro-content | Social Media | Content |
| canvas-design | Community | Visual mockups via Claude Canvas | Visual Content | Content |
| lead-magnets | GTM Stack | High-conversion downloadable resources | Marketing Funnels | Content |
| pdf | `anthropics/skills` | Extract tables from dense contracts | Data Extraction | Corporate |
| docx | `anthropics/skills` | Word docs with tracked changes | Legal Operations | Corporate |
| xlsx | `anthropics/skills` | Spreadsheet generation + formula analysis | Financial Reports | Corporate |
| icp-skill | GTM Stack | Target market details persistent per session | Market Strategy | Corporate |
| comp-analysis | GTM Stack | Competitive intelligence presentation | Strategic Insight | Corporate |

---

## Installation Quick Reference

### Tier 1: Check first (may already exist)
```
/skills   →  scan available list before installing
```

### Tier 2: Install from maintained repos
```bash
# obra/superpowers (engineering focused)
git clone https://github.com/obra/superpowers.git ~/.claude/skills/superpowers

# anthropics/skills (official Anthropic maintained)
# Install via Claude Code → Plugins → Browse
```

### Tier 3: Custom project-level skill
```
[project]/.claude/skills/[skill-name]/SKILL.md
```
Use `skill: "skill-creator"` to scaffold new ones.

---

## Coach Delivery Notes

**Session type:** Tool selection + skills orientation  
**Applicable to:** Course 2 (Founders) Module 1, Course 3 (Dev Teams) Module 1  
**Duration:** 20 minutes  
**Format:** Show catalog → identify 3 skills relevant to client's workflow → attempt implicit prompting first → install only confirmed gaps

**Decision gate:** Does client need this skill RIGHT NOW for current bottleneck?  
- Yes → install  
- Maybe → attempt implicit prompting first  
- No → document in notes, revisit quarterly

---

## Related Assets

- `skill_claude_skills_framework.md` — foundational orientation module (prerequisite)
- `gtm_claude_stack_integration_strategy.md` — GTM deployment context for corporate skills
- `skill_use_case_matrix.md` — maps AI use cases to business functions (cross-reference)
- Course 2 Module 1: AI-First Operations (Founders)
- Course 3 Module 1: Dev Workflow Setup (Dev Teams)
