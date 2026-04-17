---
marp: true
theme: default
paginate: true
backgroundColor: #0d1117
color: #e8e4f8
style: |
  section { font-family: 'Inter', sans-serif; padding: 50px 60px; }
  h1 { color: #00e5ff; font-size: 2rem; border-bottom: 2px solid #2a2448; padding-bottom: 12px; margin-bottom: 20px; }
  h2 { color: #a78bfa; font-size: 1.5rem; margin-bottom: 14px; }
  h3 { color: #ffd166; font-size: 1rem; text-transform: uppercase; letter-spacing: 1.5px; }
  strong { color: #10d98a; }
  em { color: #ff8c42; font-style: normal; font-weight: 700; }
  table { width: 100%; border-collapse: collapse; font-size: 0.82rem; margin: 12px 0; }
  th { background: #16132b; color: #00e5ff; padding: 10px 14px; text-align: left; }
  td { padding: 9px 14px; border-bottom: 1px solid #2a2448; }
  blockquote { border-left: 4px solid #00e5ff; background: rgba(0,229,255,0.05); padding: 14px 20px; margin: 16px 0; border-radius: 0 8px 8px 0; }
  .new { background: rgba(16,217,138,0.1); border: 1px solid rgba(16,217,138,0.3); border-radius: 8px; padding: 12px 16px; margin: 10px 0; }
  .beta { background: rgba(255,209,102,0.1); border: 1px solid rgba(255,209,102,0.3); border-radius: 8px; padding: 12px 16px; margin: 10px 0; }
  .action { background: rgba(255,77,109,0.1); border: 1px solid rgba(255,77,109,0.3); border-radius: 8px; padding: 12px 16px; margin: 10px 0; }
  .columns { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; }
  footer { color: #4a4270; font-size: 0.68rem; }
footer: "Claude Platform Updates — April 2026 | V's Teaching Series"
---

<!-- _class: lead -->
# What's New in Claude
## April 2026 — The Month AI Got Serious About Enterprise

**The short version:** Anthropic shipped an always-on agent runtime, a two-model cost architecture, and native 1M context. The way you build with Claude changed this month.

*V — Senior AI Consultant | 7+ years Financial Services AI*

---

# Why This Month Matters

Three things shipped in April 2026 that change the economics and architecture of AI agents:

| Feature | What changed | Why it matters |
|---------|-------------|----------------|
| **Managed Agents** | Anthropic hosts your agent runtime | No more "it stopped when I closed my laptop" |
| **Advisor Tool** | Two-model architecture | Expert quality at fraction of the cost |
| **1M Context GA** | No beta header, no extra config | Feed an entire document library into one session |

> *"The agents that matter in 2026 close loops — they pay the bill, find the flight, block the calendar. This month's releases make that possible without building the infrastructure yourself."*

---

# Feature 1: Claude Managed Agents
## The always-on runtime — April 8, 2026

<div class="new">

✅ **LIVE NOW** — Available to all API accounts, no access request needed

</div>

**The problem it solves:**
Before: Your agent ran on your laptop. Close the browser → agent stops.
After: Your agent runs on Anthropic's cloud. You walk away → work continues.

**The four concepts:**

| Concept | What it is |
|---------|-----------|
| **Agent** | Your defined brain — model + system prompt + tools |
| **Environment** | Cloud container with pre-installed packages |
| **Session** | One run of the agent on a specific task |
| **Events** | Messages between your app and the agent |

**Pricing:** Standard token costs + **$0.08/session-hour** (a 10-min task ≈ £0.01 extra)

---

# Managed Agents — The Setup

**Five steps from zero to running:**

```python
import anthropic
client = anthropic.Anthropic(api_key="your-key")

# 1. Create the agent once (save the ID)
agent = client.beta.agents.create(
    model="claude-sonnet-4-6",
    name="Compliance Auditor",
    system_prompt="Review contracts against FCA/GDPR. Flag RED/AMBER/GREEN.",
    tools=[{"type": "bash"}, {"type": "file_operations"}],
    betas=["managed-agents-2026-04-01"]
)

# 2. Start a session
session = client.beta.agents.sessions.create(agent_id=agent.id,
    betas=["managed-agents-2026-04-01"])

# 3. Send your task — then walk away
client.beta.agents.sessions.events.create(
    agent_id=agent.id, session_id=session.id,
    content="Review this contract for compliance issues.",
    betas=["managed-agents-2026-04-01"])
```

<div class="action">

🔴 **Required beta header:** `managed-agents-2026-04-01` on all requests

</div>

---

# Managed Agents — For Non-Technical Clients

**They don't touch code. Here's what they see:**

```
CLIENT EXPERIENCE:

1. Install Claude Cowork desktop app
   ↓
2. V configures the agent + scheduled tasks once
   ↓
3. Client types: "Analyse this contract" (or it runs automatically)
   ↓
4. Results appear — agent ran in Anthropic's cloud
   ↓
5. Client closes laptop. Agent finishes. Results waiting.
```

> **V's pitch:** *"You install one app. I configure your AI workforce. It runs in Anthropic's cloud — not your laptop, not your server. You just check the results."*

**Cowork = Managed Agents with a friendly UI.** The Cowork scheduled tasks you already have running ARE managed agents infrastructure.

---

# Feature 2: The Advisor Tool
## Two-model architecture — April 9, 2026

<div class="beta">

🟡 **BETA** — Requires header: `advisor-tool-2026-03-01`

</div>

**The insight:** Most of an agent's work is execution (cheap). The hard part is strategy (expensive). Use different models for each.

```
WITHOUT ADVISOR TOOL:
  Opus 4.6 does everything → £££ per run

WITH ADVISOR TOOL:
  Haiku 4.5 executes (fast, cheap)  → 95% of tokens
  Opus 4.6 advises strategically    → 5% of tokens
  Result: near-Opus quality at Haiku prices
```

**Real example — Compliance Review:**
- Haiku reads the contract, flags potential issues (fast)
- Opus advises: "You missed the data retention clause on page 7 — that's a GDPR violation"
- Final output: expert-level, fraction of the cost

---

# Advisor Tool — The Code

```python
response = client.messages.create(
    model="claude-haiku-4-5-20251001",    # Fast executor
    max_tokens=4000,
    system="You are a compliance analyst.",
    messages=[{"role": "user", "content": "Review this contract..."}],
    tools=[{
        "type": "advisor",
        "advisor_model": "claude-opus-4-6",    # Smart advisor
        "advisor_system": """You are a senior compliance director.
        When the analyst drafts a finding, review it.
        Flag anything they missed. Be specific about regulatory references."""
    }],
    extra_headers={"anthropic-beta": "advisor-tool-2026-03-01"}
)
```

**Client pitch:** *"We use a two-model architecture. A fast model drafts, an expert model reviews. You get partner-level quality at associate-level speed and cost."*

---

# Feature 3: 1M Token Context — Now Free
## March 13, 2026 — No beta header needed

**What changed:** Opus 4.6 and Sonnet 4.6 now handle 1 million tokens at standard pricing, with zero special configuration.

**In numbers:**
- 1M tokens ≈ 750,000 words ≈ 10 average novels
- Previous limit: 200K tokens (still very large)
- Price: Standard rate for first 200K, long-context pricing after

**Practical uses:**

| Use case | What you can now do |
|---------|-------------------|
| FS due diligence | Feed entire data room into one session |
| Healthcare | Patient history + all clinical guidelines in context |
| BA work | SharePoint document library → BA agent reads all of it |
| Teaching | Entire curriculum + student history in one session |

```python
# Just works — no special config
response = client.messages.create(
    model="claude-sonnet-4-6",    # 1M context built in
    messages=[{"role": "user", "content": massive_document}]
)
```

---

# Feature 4: Automatic Caching
## February 19, 2026 — One field, huge savings

**Before:** You had to manually set cache breakpoints throughout your prompts.
**After:** Add one field. Cache moves forward automatically as conversations grow.

```python
response = client.messages.create(
    model="claude-sonnet-4-6",
    cache_control={"type": "auto"},    # ← One line. That's it.
    messages=[...]
)
```

**What this means in cost:**
- Cache hit = 90% cost reduction on repeated content
- Your system prompt (with soul.md, memory.md etc.) gets cached
- Every follow-up message reuses that cache → near-zero cost for context
- **For V's teaching platform:** Students' SOUL.md + SKILL.md cached after first message. Each question costs pennies, not pounds.

---

# Feature 5: Memory Tool — Now GA
## September 2025, GA in February 2026

Native persistent memory — Claude stores and retrieves information across sessions automatically.

**Without memory tool:** Each session starts fresh. You re-load MEMORY.md manually.
**With memory tool:** Claude builds its own memory bank. Remembers across sessions.

```python
tools = [
    {"type": "memory"},   # Claude manages its own memory
    {"type": "bash"}
]
# Claude automatically stores things it should remember
# and retrieves them in future sessions
```

**How this upgrades ICM:**
- `memory.md` (your file) = strategic memory (quarterly review)
- Native memory tool = tactical memory (automatic, continuous)
- Combined: the best of both — you control strategy, Claude manages tactics

---

# Model Migration — Action Required by June 15

<div class="action">

🔴 **DEADLINE: June 15, 2026** — Sonnet 4 and Opus 4 retire. Update your code NOW.

</div>

**Find and replace these strings in your agents and code:**

| Old (deprecated) | New (current) | Notes |
|-----------------|---------------|-------|
| `claude-sonnet-4-20250514` | `claude-sonnet-4-6` | Faster + cheaper |
| `claude-opus-4-20250514` | `claude-opus-4-6` | Adaptive thinking |

**Check your files:**
```bash
# Find any deprecated model strings
grep -r "claude-sonnet-4-20250514\|claude-opus-4-20250514" ~/mcmehmios/
# Replace them all
```

**Also deprecated:**
- Claude Haiku 3 → retire April 19. Use `claude-haiku-4-5-20251001`

---

# The Full 2026 Feature Map

Everything that shipped in the last 12 months — your reference card:

| Feature | Status | Since | Key use |
|---------|--------|-------|---------|
| Managed Agents | ✅ Beta | Apr 2026 | Always-on cloud agents |
| Advisor Tool | ✅ Beta | Apr 2026 | Two-model cost architecture |
| 1M Context | ✅ GA | Mar 2026 | Entire document libraries |
| Automatic Caching | ✅ GA | Feb 2026 | 90% cost reduction |
| Claude Sonnet 4.6 | ✅ GA | Feb 2026 | Best balanced model |
| Claude Opus 4.6 | ✅ GA | Feb 2026 | Best reasoning model |
| Memory Tool | ✅ GA | Feb 2026 | Cross-session persistence |
| Web Search | ✅ GA | Feb 2026 | No beta header needed |
| Code Execution | ✅ GA | Feb 2026 | Free with web search |
| Agent Skills | ✅ GA | Oct 2025 | Folder-based skill system |
| Structured Outputs | ✅ GA | Jan 2026 | Guaranteed JSON schemas |
| Compaction API | ✅ Beta | Feb 2026 | Infinite conversation length |
| Fast Mode (Opus) | 🔬 Preview | Feb 2026 | 2.5x faster, premium price |

---

# What This Means for V's Business

Every new feature = a new pitch angle or delivery improvement:

<div class="columns">
<div>

**New pitches unlocked:**
- "Always-on agents in Anthropic's cloud" → Managed Agents
- "Two-model architecture, expert quality" → Advisor Tool
- "AI that reads your whole document library" → 1M Context
- "Costs 90% less after first message" → Automatic Caching

</div>
<div>

**Delivery improvements:**
- Your agents don't stop when laptop closes
- Complex multi-doc analysis now trivial
- Teaching platform cost drops significantly
- Students' context persists across sessions

</div>
</div>

> **The compound effect:** Each new feature reduces your cost or increases your client value. Stack them all and a compliance auditor that cost £50/run in 2025 costs £2/run in 2026 with better output.

---

# Speaking Points — Use These This Week

**For LinkedIn posts:**
> *"Anthropic shipped an always-on agent runtime this month. Your AI no longer stops when you close your laptop. This changes the economics of what you can automate."*

**For client conversations:**
> *"The advisor tool pairs a fast cheap model with a smart expensive one. You get expert-level output at fraction of the cost. I deploy this for compliance reviews — the results match what a senior analyst produces."*

**For teaching (non-technical):**
> *"Think of managed agents like hiring staff on Anthropic's payroll. You write the job description. They work. You check the results. You don't manage their computer, their hours, or their setup."*

**For thought leadership:**
> *"The pattern that's emerging: define the task in plain English files, let the cloud infrastructure run it, review the output. The AI practitioner of 2026 is more manager than coder."*

---

<!-- _class: lead -->

# The One-Sentence Summary

> *Every feature shipped this month moves AI from something you do to something that runs for you.*

**Managed Agents** — it runs without your laptop
**Advisor Tool** — it's smart without being expensive
**1M Context** — it reads everything
**Auto Caching** — it remembers cheaply

*V — Senior AI Consultant*
*Next: Set up your first Managed Agent → platform.claude.com*
