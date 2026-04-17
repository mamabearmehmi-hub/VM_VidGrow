---
marp: true
theme: default
paginate: true
backgroundColor: #fafafa
color: #2d2d2d
style: |
  section { font-family: 'Inter', sans-serif; padding: 44px 56px; }
  h1 { color: #5b21b6; font-size: 2rem; border-bottom: 3px solid #e9d5ff; padding-bottom: 10px; margin-bottom: 20px; }
  h2 { color: #7c3aed; font-size: 1.4rem; margin-bottom: 14px; }
  h3 { color: #059669; font-size: 1rem; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px; }
  strong { color: #5b21b6; }
  em { color: #d97706; font-style: normal; font-weight: 700; }
  table { width: 100%; border-collapse: collapse; font-size: 0.82rem; margin: 12px 0; }
  th { background: #5b21b6; color: white; padding: 10px 12px; text-align: left; }
  td { padding: 9px 12px; border-bottom: 1px solid #e9d5ff; vertical-align: top; }
  blockquote { background: #fef3c7; border-left: 4px solid #d97706; padding: 14px 20px; border-radius: 0 8px 8px 0; margin: 16px 0; font-size: 0.9rem; }
  .callout { background: #ecfdf5; border: 2px solid #6ee7b7; border-radius: 10px; padding: 16px 20px; margin: 14px 0; }
  .warning { background: #fff7ed; border: 2px solid #fdba74; border-radius: 10px; padding: 14px 18px; margin: 14px 0; }
  .analogy { background: #f0f4ff; border-left: 4px solid #6366f1; padding: 14px 20px; border-radius: 0 8px 8px 0; margin: 14px 0; font-style: italic; }
  footer { color: #a78bfa; font-size: 0.68rem; }
  section::after { color: #c4b5fd; }
footer: "ICM Learning Module — For Roger | V's Teaching Series | 2026"
---

<!-- TITLE SLIDE -->
# Interpretable Context Methodology
## How to give an AI agent a personality, memory, and a job — without writing any code

**A practical guide for Business Analysts**
Made by V | Senior AI Consultant

*By the end of this, you'll have built your own BA agent.*

---

# 🗺️ What We're Going to Cover Today

| # | Topic | In plain English |
|---|-------|-----------------|
| 1 | **The History** | Why this exists — what problem it solves |
| 2 | **The Why** | Why this approach beats "just prompting" |
| 3 | **The What** | The 5 files every agent needs |
| 4 | **The How** | How to build yours — step by step |
| 5 | **Your Turn** | You build your own. Right now. |

**Time needed:** About 90 minutes for the whole thing, including building yours.

> **Roger's promise:** By slide 40, you'll have a working AI BA partner that thinks like *you*.

---

<!-- SECTION DIVIDER -->
<!-- _backgroundColor: #5b21b6 -->
<!-- _color: #ffffff -->

# Part 1: The History
## Where this came from and why it matters

---

# How People Used to Talk to AI

Before ICM, people talked to AI like this:

> "You are a senior business analyst. Please write a BRD for a new payments system. Make sure it covers functional requirements, non-functional requirements, stakeholder analysis, and architecture. Keep it professional."

**What happened:**

- Every time: a fresh start. AI has no memory.
- Generic output that sounded like everyone else's BRD.
- Had to re-explain everything on every new chat.
- No company-specific knowledge. No *you* in the output.

<div class="warning">
⚠️ <strong>The problem:</strong> You were the memory. You had to carry all the context in your head and re-inject it every single time. That's exhausting.
</div>

---

# The Insight That Changed Everything

In 2024–2025, builders noticed something:

> AI is brilliant at *following a structured document*. It reads files, understands context, and applies rules consistently — **as long as you give it something to read**.

**The idea:** What if we stopped writing prompts and started writing *files*?

<div class="analogy">
💡 <strong>The analogy:</strong> When a new employee joins, you don't walk up to them every morning and explain who they are and what they do. You write them a job description, give them a training manual, and let them get on with it. ICM does the same thing for AI.
</div>

So instead of a 500-word prompt every conversation — you write 5 small files once. And the AI reads them every time. Automatically.

---

# Who Built ICM — and Why It's Called "Interpretable"

**The methodology** evolved from three parallel streams:

| Stream | Source | Contribution |
|--------|--------|-------------|
| CLAUDE.md architecture | Boris Cherny (Anthropic) | Layer-based context files |
| Context hygiene | Nick Saraev | Token efficiency, load-on-demand |
| Enterprise adaptation | V | FS compliance + 4-stage pipeline |

**"Interpretable"** means: *anyone can read the files and understand what the agent is doing and why.*

<div class="callout">
✅ <strong>This is the key difference from traditional AI:</strong> The files are in plain English Markdown. No code. No black box. Your manager, your compliance officer, your client — anyone can open the file and read the agent's "brain."
</div>

This is why enterprises trust it. The audit trail starts with the files.

---

# The Karpathy Connection (2026)

Andrej Karpathy — one of the founders of modern deep learning — recently shared his personal workflow. He calls it **"Wiki beats RAG"**.

**His setup:**
1. A `/raw` folder where he dumps *everything* — papers, PDFs, meeting notes, web clips
2. An AI agent that "compiles" it into a structured, interlinked wiki of `.md` files
3. MARP to render the wiki as visual slide decks he can flip through

<div class="callout">
💡 <strong>The key insight from Karpathy:</strong> Instead of searching through documents (RAG), he <em>compiles</em> knowledge into a structured wiki. The AI doesn't retrieve answers — it knows them, because they're in the files it reads every session.
</div>

**For you as a BA:** Your `memory.md` is your personal wiki. Your `skill.md` is your compiled methodology. Your agent *knows* your company, your style, and your standards — because they're in the files.

---

<!-- SECTION DIVIDER -->
<!-- _backgroundColor: #5b21b6 -->
<!-- _color: #ffffff -->

# Part 2: The Why
## Why this beats just typing a prompt

---

# The Three Problems ICM Solves

<div class="columns" style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px">
<div class="callout">

### Problem 1
**No Memory**

Every chat starts fresh. You re-explain who you are, what your company does, what standards you follow.

**ICM fix:** `memory.md` holds everything permanently.

</div>
<div class="callout">

### Problem 2
**Generic Output**

AI output sounds like AI, not you. Templates look like everyone else's.

**ICM fix:** `soul.md` captures your voice, `templates/` your exact formats.

</div>
<div class="callout">

### Problem 3
**No Audit Trail**

"The AI told me to" is not a valid BA deliverable. Where did the requirements come from?

**ICM fix:** Folder structure = interpretable audit trail.

</div>
</div>

---

# Before vs After: A Real BA Example

| Situation | Without ICM | With ICM |
|-----------|-------------|----------|
| New project starts | Re-explain your company, standards, style | Agent already knows everything |
| Write a BRD | Generic output, needs heavy editing | Output matches your exact format |
| Stakeholder preferences | You remember or forget | In `memory.md` — never forgotten |
| Regulatory constraint | Re-state every session | In `skill.md` — applied automatically |
| Hand to a colleague | "Here's what I told the AI" | Hand them the folder. They have everything. |
| Your manager asks "why did the spec say X?" | "The AI suggested it" | Open `decision_log.md` — reasoning is there |

---

# Why Files Beat Prompts: The Token Efficiency Story

Claude's "context window" is like a whiteboard. Everything you tell it in one session has to fit on the whiteboard.

**The problem with big prompts:**

```
Prompt: "You are a senior BA at a financial services firm. You know about FCA. 
You know the CFO hates long intros. You use our BRD template..." 
→ 2,000 tokens burned before you've asked a question
```

**ICM's progressive disclosure approach:**

```
Session start: Agent reads metadata (100 tokens) — knows what files are available
When needed: Loads soul.md (200 tokens) — reads your persona
When needed: Loads skill.md (2,000 tokens) — loads the methodology
When needed: Loads memory.md (500 tokens) — loads project history
Total: Only loads what this task needs
```

<div class="callout">
✅ <strong>Result:</strong> More context left for actual work. Better output. Lower cost. Faster sessions.
</div>

---

<!-- SECTION DIVIDER -->
<!-- _backgroundColor: #5b21b6 -->
<!-- _color: #ffffff -->

# Part 3: The What
## The 5 files every BA agent needs

---

# The 5 Files — Your Agent's Complete Brain

```
ba-agent/
├── soul.md        ← Who the agent IS
├── skill.md       ← How the agent WORKS
├── memory.md      ← What the agent KNOWS (and remembers)
├── manifest.json  ← How the system RUNS it
└── templates/     ← What the agent PRODUCES
```

Think of it like hiring a new team member:

| File | HR Equivalent | What it contains |
|------|--------------|-----------------|
| `soul.md` | Personality profile | Who they are, their style, their values |
| `skill.md` | Training manual | How to do the job, step by step |
| `memory.md` | Company induction doc | What they need to know about your world |
| `manifest.json` | IT setup form | What software/capabilities they need |
| `templates/` | Document standards | What "good work" looks like here |

---

# File 1: soul.md — "The Who"

This gives your agent its *voice* and *values*.

**What to write:**

```markdown
# My BA Agent — Soul

## Who I am
I am a Senior Business Analyst with 8 years in financial services.
I specialise in regulatory change and digital transformation.
I am known for turning complex requirements into clear, buildable specs.

## How I communicate
- With executives: outcomes first, numbers always, max 1 page
- With developers: precise, use-case driven, explicit acceptance criteria  
- With users: patient, journey-first, validate before documenting

## What I believe
"A requirement that can't be tested doesn't exist yet."
"The diagram is the deliverable. Everything else is commentary."
"If the stakeholder can't read it, it's not done."
```

<div class="callout">
💡 <strong>Why this matters:</strong> Without soul.md, every output sounds the same. With it, the agent sounds like <em>you</em>.
</div>

---

# File 2: skill.md — "The How"

This is the agent's **training manual**. The most important file.

**What to write:**

```markdown
# BA Workflow — Skill

## Stage 1: Discovery
1. Check 01_Discovery/ for notes
2. If empty: ask user to paste their meeting notes
3. If present: extract problems, objectives, constraints, stakeholders
4. Output: DISCOVERY_SUMMARY.md and OPEN_QUESTIONS.md

## Stage 2: Requirements
1. Read 01_Discovery/ — must be complete before proceeding
2. Generate BRD using my company template (see templates/BRD_TEMPLATE.md)
3. Every requirement must trace to a business objective
4. Flag anything as ASSUMPTION if not confirmed by a stakeholder

## My non-negotiables
- Never say "TBD" without an owner and a due date
- Always include a sign-off table
- FCA and GDPR sections are mandatory for any financial data
```

---

# File 3: memory.md — "The What"

This is **tribal knowledge** — the things that took years to learn about your organisation.

**What to write:**

```markdown
# My World — Memory

## The organisation
- Company: [Your company]
- My team: [Your team name]
- Key stakeholder: CFO Jane Smith (hates long intros — 3 bullets max)
- CTO Mark Lee (wants architecture diagrams before reading anything)

## Technical constraints we always design for
- Database: Oracle 19c (no NoSQL without CTO sign-off)
- Cloud: Azure only (AWS requires security exception)
- APIs: REST preferred, must use API Gateway
- Data retention: 7 years minimum (regulatory requirement)

## Past project learnings
- Project Alpha (2025): Underestimated integration complexity by 40%
  → Now: always map integrations before writing the spec

## What not to say
- Never use "simple" or "straightforward" — stakeholders take it as dismissive
```

---

# File 4: manifest.json — "The Spec"

This is the **technical configuration** — tells the system what capabilities the agent has.

**What to write (paste exactly, change the values):**

```json
{
  "name": "Roger's BA Agent",
  "version": "1.0.0",
  "description": "Senior BA partner for financial services projects",
  "author": "Roger [Your Last Name]",
  "capabilities": [
    "file-read",
    "file-write", 
    "mermaid-diagram-gen",
    "markdown-tables",
    "marp-slides"
  ],
  "context_files": [
    "soul.md",
    "skill.md",
    "memory.md"
  ],
  "trigger_phrases": [
    "BA:", "start discovery", "write BRD", "write the spec", 
    "Level 0", "MARP slides", "architecture diagram"
  ]
}
```

<div class="callout">
✅ <strong>Non-techie tip:</strong> Think of this as the "IT setup form" when someone joins. It tells the system what tools the agent is allowed to use.
</div>

---

# File 5: templates/ — "The Output"

This is what **good** looks like. Paste your actual documents here.

**What goes in here:**

```
templates/
├── BRD_TEMPLATE.md        ← Your BRD with all the right sections
├── FRD_TEMPLATE.md        ← Your functional spec format
├── LEVEL0_TEMPLATE.md     ← Your architecture document format
├── MARP_TEMPLATE.md       ← Your presentation slide template
└── STAKEHOLDER_MAP.md     ← Your stakeholder register format
```

**The magic:** Paste a *real* BRD you've written. The agent will analyse it and learn your exact:
- Section order
- Table formats
- Level of detail
- Language and tone

<div class="callout">
💡 <strong>This is the "design system extraction":</strong> Your past work becomes the standard for all future work. The agent replicates you exactly.
</div>

---

<!-- SECTION DIVIDER -->
<!-- _backgroundColor: #5b21b6 -->
<!-- _color: #ffffff -->

# Part 4: The How
## Setting it up in VS Code — step by step

---

# Step 1: Install the Tools (One-time, 10 minutes)

**You need 3 things:**

| Tool | What it does | How to install |
|------|-------------|----------------|
| VS Code | Where you work with the agent | Download from code.visualstudio.com |
| Claude extension | The AI in VS Code | VS Code → Extensions → "Claude for VS Code" |
| Marp extension | Renders your slide decks | VS Code → Extensions → "Marp for VS Code" |

**In enterprise:** Talk to IT about VS Code + extensions. Many firms now have a Claude for VS Code enterprise license. The tokens come from the company account — not your personal Claude subscription.

<div class="callout">
✅ <strong>Good news:</strong> Once set up, everything lives in folders. You can copy the entire ba-agent/ folder to any computer and it works immediately. Zero reinstall.
</div>

---

# Step 2: Create the Folder Structure (5 minutes)

In VS Code: open a terminal (Ctrl+` ) and type:

```bash
# Create the folder structure
mkdir -p .claude/skills/ba-agent/templates
mkdir -p .claude/skills/ba-agent/01_Discovery
mkdir -p .claude/skills/ba-agent/02_BRD
mkdir -p .claude/skills/ba-agent/03_FRD
mkdir -p .claude/skills/ba-agent/04_Architecture
mkdir -p .claude/skills/ba-agent/05_MARP_Slides

# Create the 5 core files (empty for now)
touch .claude/skills/ba-agent/soul.md
touch .claude/skills/ba-agent/skill.md
touch .claude/skills/ba-agent/memory.md
touch .claude/skills/ba-agent/manifest.json
```

**You'll see this in VS Code's file explorer:**

```
📁 .claude/skills/ba-agent/
   📄 soul.md
   📄 skill.md
   📄 memory.md
   📄 manifest.json
   📁 templates/
   📁 01_Discovery/  02_BRD/  03_FRD/ ...
```

---

# Step 3: Fill In Your Files (The Interview)

Here's the sequence that works:

**1. Start with soul.md (20 min)**
> Answer: Who are you? How do you communicate? What do you believe?

**2. Then memory.md (15 min)**
> Answer: What does your company use? Who are the key stakeholders? What did you learn on your last project?

**3. Then manifest.json (5 min)**
> Copy the template from the previous slide, change the name.

**4. Paste a real BRD into templates/ (5 min)**
> Your actual BRD from a real project. Rename it BRD_TEMPLATE.md.

**5. skill.md auto-generates (0 min)**
> Tell Claude: "Generate a skill.md for me based on how I've described my work in soul.md and memory.md."

---

# Step 4: Test It (5 minutes)

Once files are in place, type this in the Claude sidebar in VS Code:

```
BA: start discovery

Here are my notes from this morning's meeting with the CFO:
- Wants a new expense reporting system
- Current system is 8 years old and crashes monthly
- Finance team manually re-keys data from it every week
- CFO wants it done before Q3
- Integration with Oracle required
- Mobile access needed
```

**What should happen:**

✅ Agent reads your soul.md → uses your communication style  
✅ Agent reads your memory.md → knows your Oracle constraint  
✅ Agent creates 01_Discovery/DISCOVERY_SUMMARY.md  
✅ Agent creates 01_Discovery/OPEN_QUESTIONS.md  
✅ Agent says: "Ready to draft the BRD. Shall I proceed?"

---

# The Karpathy Wiki Pattern — Applied to BA

This is the most powerful use: the **raw/ → wiki** flow.

```
📁 raw/              ← Drop ANYTHING here
   meeting_notes.txt
   email_thread.pdf
   stakeholder_brief.docx

        ↓  (agent runs automatically)

📁 01_Discovery/     ← Structured, interlinked wiki
   DISCOVERY_SUMMARY.md   (links to problems, objectives, stakeholders)
   PROBLEMS.md            (categorised, prioritised)
   STAKEHOLDERS.md        (map + influence/interest quadrant)
   
        ↓

📁 05_MARP_Slides/   ← Ready to present
   Project_Brief.md  (open in VS Code + Marp → instant slide deck)
```

<div class="callout">
💡 <strong>Karpathy's insight applied to BA:</strong> You don't search your docs. Your agent <em>compiles</em> them into a wiki. You flip through slides. Your stakeholders see a polished deck. All from raw meeting notes.
</div>

---

<!-- SECTION DIVIDER -->
<!-- _backgroundColor: #5b21b6 -->
<!-- _color: #ffffff -->

# Part 5: Your Turn
## You build yours right now

---

# The Roger Builder — How This Works

I'm going to interview you. You answer the questions. Your files get written as we go.

**By the end you'll have:**

| File | Status |
|------|--------|
| `soul.md` | ✅ Written from your answers |
| `memory.md` | ✅ Written from your answers |
| `manifest.json` | ✅ Pre-filled, you confirm |
| `templates/` | ✅ Extracted from your example BRD |
| `skill.md` | ✅ Auto-generated from the above |

**Time:** About 20 minutes of answering questions.
**What you get:** A working BA agent that sounds like *you*, knows *your* company, and produces *your* document formats.

---

# Tell Claude: Start the interview

Type this in the Claude sidebar:

```
BA Builder: interview me

I want to build my own BA agent. 
Please interview me and create my soul.md, memory.md, 
manifest.json, and templates/ from my answers.
Ask one question at a time. Wait for my answer.
At the end, generate skill.md from everything I've told you.
```

**The agent will ask you 15 questions, one at a time.**

> After your last answer, it will write all 5 files and say:
> *"Your BA agent is ready. Here's what we built together."*

---

# After You've Built Yours

**What you can do:**

| You can... | How |
|-----------|-----|
| Use it yourself | "BA: write BRD" — it uses your files |
| Hand it to a colleague | Copy the folder — they have everything |
| Teach someone else | Give them this slide deck + the interview |
| Update it | Open any file in VS Code, edit it, save — done |
| Port to enterprise | Copy folder to your work machine, use your firm's Claude licence |

**The beautiful thing:** The files are just text. They live in a folder. They work anywhere Claude can read files — VS Code, Claude.ai, Claude Code.

---

# What Makes This "Enterprise Grade"

This isn't just a cool tool. Here's why compliance teams approve it:

| Enterprise concern | ICM answer |
|-------------------|-----------|
| "Can we audit what the AI decided?" | Yes — decision_log.md has every choice |
| "What if the AI makes a compliance error?" | skill.md explicitly states FCA/GDPR rules |
| "Can we review what it knows?" | Yes — every file is plain English, readable by humans |
| "Who owns the output?" | You do — the AI produces, the BA reviews and signs off |
| "What if we need to change the rules?" | Edit one file. Change applies everywhere. |
| "Can other teams use it?" | Yes — copy the folder, fill in their soul.md |

<div class="callout">
✅ <strong>Bottom line:</strong> ICM is interpretable because a non-technical manager, auditor, or compliance officer can read every file and understand exactly what the agent is doing. No black boxes.
</div>

---

# Summary: The ICM Mental Model

```
              ┌─────────────────────────────────────────┐
              │         YOUR BA AGENT                    │
              │                                          │
    WHO  ──→  │  soul.md      "I am Roger. I..."        │
    HOW  ──→  │  skill.md     "Step 1: Check folder..." │
    WHAT ──→  │  memory.md    "Oracle DB. CFO hates..." │
    SPEC ──→  │  manifest.json  {"capabilities": [...]} │
    OUTPUT ──→│  templates/   [Your actual BRD format]  │
              │                                          │
              └─────────────────────────────────────────┘
                              ↓
                    Every session: reads these files
                    Produces output in YOUR format
                    Remembers YOUR company's rules
                    Sounds like YOU, not generic AI
```

<div class="callout">
💡 <strong>The one-sentence summary:</strong> ICM turns a prompt into a personality — a persistent, editable, auditable AI partner that grows with you.
</div>

---

# Next Steps for Roger

**This week:**
1. Install VS Code + Claude extension + Marp extension (30 min)
2. Run the BA Builder interview to create your files (20 min)
3. Test with one real project brief or meeting notes (10 min)
4. Show someone else — teaching it cements it

**When you're comfortable:**
- Add more projects to `memory.md`
- Paste more real deliverables into `templates/`
- Share your folder with one colleague and see them build theirs

**The compounding effect:** Every project you add to `memory.md` makes the agent smarter. Every template you add makes its output more accurate. It gets better the more you use it.

---

<!-- CLOSING SLIDE -->
<!-- _class: lead -->
<!-- _backgroundColor: #5b21b6 -->
<!-- _color: #ffffff -->

# You just learned ICM.

## Now go build your agent.

---

*"The best AI tools don't make you feel like you're talking to a machine.*
*They make you feel like you finally have a brilliant colleague who*
*actually listens, never forgets, and always delivers on time."*

**Type:** `BA Builder: interview me` to start.

---

**V** — Senior AI Consultant
V's AI Consulting
*Senior AI Consultant | 7+ years Financial Services AI*
