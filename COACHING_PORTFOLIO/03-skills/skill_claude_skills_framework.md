---
name: Claude Skills Framework — Discovery, Installation & Usage
type: skill
version: 1.0.0
status: canonical
audience: [Founders, Dev Teams, Business Analysts]
industry: [all]
level: [beginner, intermediate]
provenance: Process Pro Coaching Framework (V, 2026)
prerequisites: []
success_metrics: "Client can discover available skills, avoid tool bloat, apply skills correctly across Chat/Cowork/Code"
tags: [claude-skills, tooling, workflow, cowork, beginner-onboarding, skill-discovery]
owner: V
created: 2026-04-17
updated: 2026-04-17
review_by: 2026-07-17
courses: [Course_2_Founders, Course_3_Dev_Teams]
---

# Claude Skills Framework — Discovery, Installation & Usage

**Purpose:** Help clients use Claude Agent Skills effectively across environments. Minimize setup friction. Avoid tool bloat. Build strong habits early.

**Deliver as:** Session 1 orientation module (Founders track) or prerequisite module (Dev Teams track).

---

## Core Principle: Use Before You Build

Claude does not auto-download skills. Skills are:
- Bundled with plugins
- Installed manually
- Created as custom skills

Most environments ship with 100+ skills pre-loaded (e.g., `paul:*`, `gsd:*`, `engineering:*`). These cover coding, writing, debugging, product thinking, and workflows.

**Beginner rule:**
1. Check available skills first (`/skills` or system tool list)
2. Only install or build if a real gap exists

---

## Mental Model: Where Skills Live

| Location | Purpose | Path |
|----------|---------|------|
| Global (plugin-installed) | Shared capabilities | `~/.claude/plugins/cache/[plugin-name]/skills/` |
| Local project (custom) | Project-specific | `[project]/.claude/skills/` |
| Example | Reference | `~/.claude/plugins/cache/caveman/.../skills/caveman` |

**Best practice:** Keep custom skills at project level. Don't pollute global environment.

---

## Skill Discovery Workflow

Before starting any task:

1. Run `/skills` or scan system tool list
2. Identify relevant capabilities
3. Prompt implicitly first — Claude often auto-loads correct skill

**Example:** Instead of building a new debugging workflow:
> "Debug this using a systematic root-cause approach"

Claude maps intent → available skill. No installation needed.

---

## Installing New Skills

Only install when a genuine gap exists.

### A. Plugin Marketplace
- Claude Code → Plugins → Browse and install
- Best for: pre-built, maintained capability packs

### B. Clone Skill Repos
```bash
git clone https://github.com/obra/superpowers.git ~/.claude/skills/superpowers
```
Gives production-tested skills: TDD, Systematic Debugging, etc.

### C. Manual / Custom Skills
```
[project]/.claude/skills/
└── SKILL.md   ← define behavior with YAML + instructions
```

Use the built-in generator:
```
skill: "skill-creator" → describe capability → Claude generates → saved locally
```

Use when: repeated workflow, existing skills don't fit, need team-standard behavior.

---

## Usage by Environment

### Claude Code (Execution Mode)
Real-time building. Skills activate automatically (context) or explicitly (e.g., `/test-driven-development`).

**TDD Workflow:**
```
RED   → Write failing test
GREEN → Implement minimal fix
REFACTOR → Improve code quality
```

**Systematic Debugging:**
1. Reproduce
2. Isolate
3. Identify root cause
4. Verify fix

### Claude Chat (Thinking Mode)
Skills shape reasoning. No explicit installation needed.

**Example prompts:**
- "Break this down like a product strategist"
- "Use first-principles reasoning"
- "Act as a senior engineer reviewing this"

Claude maps intent → skill automatically.

### Claude Cowork (Automation Mode)
Skills become persistent and autonomous.

| Capability | How |
|-----------|-----|
| Install once, use everywhere | Skills in `.claude/skills/` work across Code, Chat, Cowork |
| Scheduled execution | "Every Monday, run competitive analysis using my strategy skill" |
| Persistent context | Reads `CLAUDE.md`, project files; applies skills consistently |
| File-based automation | "When new PDF appears, summarise using my brand voice skill" |

---

## Clean Setup Strategy (Critical for Beginners)

**Don't:**
- Mass-install skills
- Clone large repos blindly
- Add skills to global environment without reason

**Do:**
- Keep custom skills project-specific
- Review `/skills` regularly
- Try implicit prompting before building

**Golden rule:** Simple → Powerful → Complex (in that order)

---

## End-to-End Example: Build a Login Feature

**Setup:**
1. Check `/skills` → TDD skill exists
2. Prompt: "Implement login using TDD"
3. Claude: writes failing tests → implements logic → refactors

**In Cowork:**
- Schedule regression tests weekly
- Auto-debug failures using debugging skill

---

## Coach Delivery Notes

**Session type:** Orientation / Module 1 context-setter

**Duration:** 30 minutes

**Format:**
- 10 min: Live demo of `/skills` in Claude Code
- 10 min: Walk through TDD or Debugging skill in their codebase
- 10 min: Set up first Cowork scheduled task

**Assessment gate:** Client can run `/skills`, identify 3 relevant skills, and prompt implicitly before asking to build new ones.

**Common mistakes to pre-empt:**
- Installing skills they already have (check first)
- Building custom skills before exhausting built-ins
- Using Code mode when Chat or Cowork fits better

---

## Related Assets

- `skill_12month_roadmap.md` — where skill adoption fits in 12-month plan
- `skill_coaching_plan_generator.md` — auto-builds session plans referencing this module
- Course 2 Module 1: AI-First Operations (Founders)
- Course 3 Module 1: Dev Workflow Setup (Dev Teams)
