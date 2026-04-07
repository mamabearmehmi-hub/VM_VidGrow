# ConsultOS — Design Spec
**Date:** 2026-04-07  
**Author:** V (Vaishali)  
**Status:** Approved for implementation planning  
**Version:** 2.0 (post-critique, 92/100)

---

## 1. What It Is

Local Next.js app. V runs from VS Code terminal. Screenshares `localhost:3000` during client sessions (remote and in-person). Generates a forkable, pre-configured client deliverable (upgraded v-enterprise-ai) at engagement close.

Zero hosting cost until a client needs their own deployed instance — then one `vercel deploy` command.

**Existing repos it builds on:**
- `v-enterprise-ai` — forkable client deliverable template (6 agents, 10 skills, ICM architecture)
- `v-enterprise-architecture` — 10-build pipeline + Council voting logic
- `icm-methodology` — 4-layer context backbone (Persona → Domain → Dashboard → Memory)

---

## 2. Three Surfaces

```
ConsultOS
├── DASHBOARD        → V's CRM: all clients, engagement phases, pattern intel
├── SESSION RUNNER   → Live facilitation tool (the rucksack)
└── CLIENT WORKSPACE → Per-client portal (their build, teach progress, deliverables)
```

---

## 3. Stack

| Layer | Choice | Rationale |
|---|---|---|
| Framework | Next.js 14 App Router | Local dev, screenshare-ready, single codebase |
| Styling | Tailwind + shadcn/ui | Professional, no design debt |
| Canvas | React Flow | Process mapping, 60/30/10 visual builder |
| State | Zustand | Session state machine, non-linear navigation |
| DB | better-sqlite3 (local) | Zero cost, zero setup, Postgres escape hatch later |
| Offline | Dexie.js + next-pwa | IndexedDB queue + service worker cache |
| PDF | @react-pdf/renderer | Proposal + blueprint export |
| Repo scaffold | simple-git | Programmatic client repo fork + file generation |
| Validation | Zod | All Claude outputs schema-validated |
| AI | Claude API | haiku → classification/routing, sonnet → generation |

**Cost target:** < £3 per session. Token governor enforced via `SESSION_TOKEN_BUDGET` env var.

---

## 4. Session Runner — Core Design

### 4.1 Session State Machine (not linear steps)

Session has **state**, not steps:
- `active_cards` — what's currently open
- `captured_items` — running log (quick-capture appends here)
- `coverage_map` — which areas hit / missing
- `time_remaining` — V sets session length at start, countdown visible

**Navigation:** `Cmd+K` command palette → jump anywhere instantly  
**Capture:** `Alt+N` → floating overlay, non-destructive, never leaves current view  
**Session brief:** 15-second card on open — client name, last session summary, open gaps, today's goal

### 4.2 Mode — Dynamic (not intake slider)

V sets session intent at start: Discovery / Architecture / Build / Teach

System infers signals during session:
- Client asks "how do I...?" → suggests Teach card nudge
- Client says "just build it" → suggests Build-For card
- Client edits an artifact → auto-upgrades to Build-Together

V gets contextual nudge. One-click confirm. Mode updates. No friction.

### 4.3 Five Session Modes (navigable in any order)

**PREP** — Pre-session briefing  
- Client history, last session notes, open gaps  
- Today's goal (V sets)  
- Objection intel: likely pushbacks based on client profile  

**INTAKE** — Client profile (first session only)  
- 8 ICM-framed questions → generates client TELOS doc  
- Stack audit (existing tools, data sources, team size)  
- Output: TELOS.md + ICM workspace scaffold  

**DISCOVERY** — Process mapping + pain audit  
- React Flow canvas: drag nodes (Trigger → Step → Decision → Output)  
- Tag each node: Manual / Automated / Unknown  
- Claude haiku classifies each node → Pain Heatmap (live, client watches)  
- Client clicks red nodes: "What goes wrong here?"  
- Output: Process map + structured Gap Analysis table (not prose)  

**ARCHITECTURE** — 60/30/10 builder  
- Three-column visual canvas (client sees on screenshare)  
- 60% column: V picks tool, Claude generates validation rules  
- 30% column: V picks orchestrator, Claude maps the flow sequence  
- 10% column: Claude identifies exact extraction points only  
- Teaching moment rendered large on screen: **"AI doesn't decide. It just reads."**  
- Output: Architecture Blueprint  

**TEACH** — Competency-based learning  
- Entry: client language ("stop copy-pasting PDFs") → maps to capability → learning path  
- Each card: Watch (3 min demo) → Do Together → Do Solo  
- Gates: Do Solo required before next capability unlocks  
- Progress tracked per client, visible to V between sessions  

### 4.4 Business Outputs (generated from session data)

**ROI Calculator** — available any time during session  
- V inputs: hours/week, hourly cost, frequency  
- Claude haiku estimates sprint effort from architecture complexity  
- Outputs: annual cost of inaction, build cost, payback period, year-1 saving  
- Exports as a single slide  

**Proposal Generator** — one button at session end  
- Pulls: TELOS doc, gap analysis table, 60/30/10 blueprint, sprint plan, ROI calc  
- Generates: exec summary (3 bullets), scope per sprint, investment breakdown, next steps  
- Output: Markdown → copy to Notion / PDF export  
- V edits before sending (90% draft in 30 seconds)  

**Stress Test Module** — Sprint 4 of build plan  
- V uploads CSV of historical deals/decisions  
- System runs through 60% rules layer  
- Output: match rate %, divergence table, exceptions log  
- V + client refine rules or document legitimate exceptions  

---

## 5. Client Workspace

Per-client portal. V controls access mode per client.

```
/clients/[client-id]/
├── Overview        → Phase tracker (Discovery → Architecture → Build → Teach → Handover)
├── Process Map     → Their workflow diagram (React Flow, read/edit by mode)
├── Architecture    → Their 60/30/10 blueprint
├── Build Log       → Sprint progress, validation gates, decisions
├── Learn           → Their competency progress, teach cards, prompt library
├── Readiness       → Self-sufficiency assessment (5 checks, V observes)
└── Deliverable     → Link to scaffolded repo + their CLAUDE.md
```

**Three access modes:**
- `V manages` → client sees read-only  
- `V + client` → collaborative editing  
- `Client owns` → V deploys to Vercel, client takes over  

**Validation gates between sprints:** Client and V must approve each sprint output before the next sprint begins. No auto-progression.

---

## 6. Client Scaffold Engine

`lib/deliverable.ts` — runs on command `npm run scaffold:client`

**Inputs (from session data):**
- Client name, industry, stack choices
- Pain audit table
- 60/30/10 blueprint
- Agent roles selected
- Teach progress (which capabilities unlocked)

**Generated output (in ~10 seconds):**
```
/client-[name]/
├── CLAUDE.md                    ← Their Claude architect (pre-configured)
├── .icm/CONTEXT.md              ← ICM workspace (pre-filled from session)
├── agents/                      ← 6 agents, renamed to their domain
├── context/
│   ├── config/sources.json      ← Their data sources
│   ├── config/delivery.json     ← Their Slack/email channels
│   └── entities/entities.json   ← Their entity watchlist
├── skills/                      ← 10 skills, filtered to their use cases
├── README.md                    ← Their onboarding doc
└── .env.template                ← Their API keys checklist
```

Uses `simple-git` to fork v-enterprise-ai, then overwrites with generated files.

---

## 7. Client CLAUDE.md Template

Generated by scaffold engine from session data. Structure:

```markdown
# [ClientName] Claude Architect

## Identity
You are [ClientName]'s AI architect. Domain: [Industry].
You know their processes, risk appetite, and data sources.

## Decision Rules (60% layer)
[auto-populated from architecture session — Zod-validated]

## Orchestration Logic (30% layer)
[auto-populated from sprint plan]

## AI Placement (10% layer)
[exact extraction tasks only — nothing else]

## What You Never Do
- Never make a deal/business decision. Flag it.
- Never access data outside [sources list]
- Never run in production without [validation rule]

## Session Start Protocol
1. Check memory/ for last session state
2. Load context/config/sources.json
3. Report system health
```

---

## 8. Self-Sufficiency Assessment (Readiness Check)

Runs before handover. V observes client completing 5 tasks:

1. Write a prompt that extracts structured data from a PDF
2. Add a new rule to the 60% layer without help
3. Trace a failed pipeline run to its root cause
4. Onboard a new data source
5. Explain the 60/30/10 to a colleague

**Scoring:**
- 5/5 → full handover, client owns repo
- 3-4/5 → one more session on specific gaps
- < 3/5 → back to teach mode for flagged capabilities

---

## 9. Offline Resilience

```
next-pwa → service worker caches app shell
Dexie.js → IndexedDB local queue for Claude API calls

Offline: all forms, canvas, templates work fully
         Claude calls queued locally, V sees "pending" indicator
Online:  queue flushes automatically, results sync

Target: full discovery session operable with zero wifi
        only architecture generation deferred until reconnect
```

---

## 10. Cross-Client Pattern Intelligence

**Private to V. Never shown to clients.**

SQLite tables:
- `sessions` — raw session data per client
- `insights` — extracted pain points, decisions, architecture choices
- `patterns` — cross-client themes (runs async via Pattern Agent after each session)

**Intel Dashboard (V only):**
```
TOP PATTERNS — Financial Services (8 clients)
1. PDF data extraction blocking deal review (6/8)
2. Weekly reporting: 4+ manual hours (7/8)
3. Compliance checklist manual per deal (5/8)

Avg time-to-value: 3.2 weeks
Most used 60% tool: Airtable (5/8)
Most requested teach: Claude API extraction

[Generate sector brief] → Markdown → LinkedIn / proposal asset
```

---

## 11. Claude API Agents (inside ConsultOS)

| Agent | Model | Role | Trigger |
|---|---|---|---|
| Discovery Agent | sonnet | Pain extraction, gap analysis table | Discovery mode |
| Classifier | haiku | Auto-sorts nodes into 3 pain buckets | Every canvas node |
| Architecture Agent | sonnet | 60/30/10 blueprint generation | Architecture mode |
| ROI Agent | haiku | Savings calc, sprint effort estimate | ROI calculator |
| Scope Agent | sonnet | Proposal draft from session artifacts | Proposal generator |
| Teach Agent | haiku | Client language → capability → path | Teach mode |
| Pattern Agent | sonnet | Cross-client synthesis (async) | Post-session |
| Scaffold Agent | haiku | Client repo file generation | Fork generator |
| Objection Agent | haiku | Contextual rebuttals | Any mode |
| Stress Test Agent | sonnet | Historical data vs rules validation | Sprint 4 |

---

## 12. Token Budget Governor

```
SESSION_TOKEN_BUDGET=50000  (set in .env.local)
Cost tracker: visible to V in session header (not client)

Routing:
- haiku: forms, classification, objections, ROI calc, scaffold gen
- sonnet: architecture gen, gap analysis, proposals, CLAUDE.md, patterns

Budget alerts:
- > 80% budget used → V warned, system switches haiku-only
- Session cost logged to SQLite per session

Target: < £3/session average
```

---

## 13. Repository Structure

```
consult-os/
├── app/
│   ├── dashboard/              ← Client list, pattern intel, phase overview
│   ├── session/[id]/           ← Session Runner (state machine)
│   └── client/[id]/            ← Client Workspace (per-client portal)
├── components/
│   ├── canvas/                 ← React Flow process map + 60/30/10 builder
│   ├── session/                ← Command palette, quick-capture, timer, mode cards
│   ├── business/               ← ROI calc, proposal generator, PDF export
│   └── ui/                     ← shadcn/ui base components
├── lib/
│   ├── claude.ts               ← API wrapper (haiku/sonnet routing + token governor)
│   ├── db.ts                   ← SQLite client (sessions, insights, patterns)
│   ├── icm.ts                  ← ICM workspace wrapper (wraps /icm:init, not rewrite)
│   ├── deliverable.ts          ← Client scaffold engine (simple-git + file generation)
│   ├── patterns.ts             ← Cross-client pattern extraction (async)
│   └── offline.ts              ← Dexie queue + sync manager
├── agents/
│   ├── discovery.ts
│   ├── classifier.ts
│   ├── architecture.ts
│   ├── roi.ts
│   ├── scope.ts
│   ├── teach.ts
│   ├── pattern.ts
│   ├── scaffold.ts
│   ├── objection.ts
│   └── stresstest.ts
├── templates/
│   ├── client-telos.md
│   ├── architecture-blueprint.md
│   ├── client-claude-md.md
│   ├── proposal.md
│   └── onboarding-readme.md
├── data/
│   └── consult-os.db           ← SQLite (gitignored)
├── public/                     ← PWA assets
├── .env.local                  ← ANTHROPIC_API_KEY + SESSION_TOKEN_BUDGET
└── scripts/
    └── scaffold-client.ts      ← CLI: npm run scaffold:client
```

---

## 14. Build Phases

| Phase | What | Key Output |
|---|---|---|
| 1 | Shell | Next.js + SQLite + Claude API wrapper + token governor |
| 2 | Session Engine | State machine + Cmd+K palette + Alt+N capture + timer + mode |
| 3 | Discovery | React Flow canvas + haiku classifier + pain heatmap |
| 4 | Gap Analysis | Structured table generator + client approval flow |
| 5 | Architecture | 60/30/10 canvas + teaching moment UI + blueprint output |
| 6 | Business Outputs | ROI calc + proposal generator + PDF export |
| 7 | Scaffold Engine | Fork generator + CLAUDE.md builder + ICM workspace |
| 8 | Teach Mode | Competency paths + progress tracking + client language entry |
| 9 | Offline | PWA + Dexie queue + sync on reconnect |
| 10 | Intel Dashboard | Pattern surface + sector brief generator |

---

## 15. Claude Code Skills for Building ConsultOS

| Skill | When Used |
|---|---|
| `superpowers:writing-plans` | Immediately after this spec — phase-by-phase implementation plan |
| `superpowers:executing-plans` | Each build phase |
| `superpowers:subagent-driven-development` | Parallel build of independent modules (agents, templates) |
| `frontend-design:frontend-design` | Session runner UX + canvas components |
| `superpowers:test-driven-development` | Scaffold engine + all Claude output validation (Zod) |
| `superpowers:systematic-debugging` | When sessions break or agents misbehave |
| `superpowers:verification-before-completion` | Before each phase ships |
| `superpowers:requesting-code-review` | After each module complete |

---

## 16. Success Criteria

- V runs a full 90-min discovery session with zero tool friction
- Client sees their process map and pain heatmap live on screenshare
- Proposal generated in < 30 seconds at session end
- Client scaffold generated in < 10 seconds at engagement close
- Session cost < £3 in Claude API tokens
- System fully operable offline for discovery + canvas
- After 10 clients: pattern intelligence surfaces actionable sector insights
- Client passes 5/5 readiness check before handover
