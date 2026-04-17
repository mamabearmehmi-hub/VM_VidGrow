# Episode 002 — Claude's April 2026 Releases: What Changed and Why It Matters
## Daily AI Brief | 10 Minutes | V's Teaching Series

**Topics:** Managed Agents · Advisor Tool · 1M Context · Auto Caching · Memory Tool GA  
**Sources:** platform.claude.com/docs/en/release-notes · anthropic.com/blog  
**Audience:** Business owners, FS/healthcare professionals, consultants, entrepreneurs  
**Your edge:** You're running Managed Agents in production right now. This isn't theory.

---

## PRE-RECORDING CHECKLIST
- [ ] Open `platform.claude.com/docs/en/release-notes` in browser — have it visible
- [ ] Open terminal with compliance auditor demo ready
- [ ] SAKURA_HQ.html open showing asset map
- [ ] Have these numbers ready: £0.08/session-hour, 1M tokens, 90% cache reduction

---

## FULL SCRIPT

---

### [0:00–0:30] HOOK

*[Look at camera. No warmup. Start mid-thought.]*

"Anthropic shipped five things this month that change how you build with AI. Not incrementally. Architecturally. I'm going to walk through each one, tell you what it actually does in plain English, and show you the one I'm already running in production."

---

### [0:30–2:00] CONTEXT

*[Conversational. Like you're briefing your team.]*

"Here's the pattern I've noticed across the last eighteen months of building with Claude. Every three to four months, Anthropic ships something that makes the previous best practice look quaint.

In 2024, the big unlock was tool use — Claude could finally take actions, not just answer questions. In early 2025, extended thinking gave it the ability to reason through complex problems before answering. Late 2025 brought agent skills — the folder-based approach to giving an agent a specific job.

April 2026 is the infrastructure month. The things that shipped this month aren't new capabilities. They're the plumbing that makes all the previous capabilities actually work at scale, reliably, without you having to babysit them.

The headline is Managed Agents. But there are four others you need to know about too — and one of them has a deadline you can't miss."

---

### [2:00–5:00] THE STORY

*[This is the substance. Take your time. One feature per minute.]*

"Let me go through the five. I'll keep each one to thirty seconds.

**Feature one: Managed Agents.** Launched April eighth. This is the biggest one. Before this, if you built an agent and closed your laptop, the agent stopped. Now Anthropic hosts the runtime in their cloud. You define the agent once — give it a system prompt, a set of tools, a name. Then you create sessions, send it tasks, and walk away. The agent runs on Anthropic's infrastructure until it's done. The result appears whenever you come back. For anyone who's been frustrated by agents failing mid-task when your connection drops — this solves that problem entirely.

**Feature two: The Advisor Tool.** Launched April ninth, still in beta. This one is about economics. The insight is simple: most of what an agent does is execution — reading, formatting, structuring. That's cheap work that even a small fast model can do well. The hard part is the strategic judgment. So instead of using a large expensive model for everything, you pair a small fast model for execution with a large smart model for strategic guidance. The fast model does ninety-five percent of the work. The expensive model reviews and advises on the difficult five percent. You get near-expert quality at a fraction of the cost.

**Feature three: One million token context, generally available.** This one shipped in March but became unrestricted in April. You can now feed an entire document library — thousands of pages — into a single session with Claude Sonnet 4.6 or Opus 4.6. No special configuration. No beta access. No extra setup. It's just there. For anyone in financial services doing due diligence, or healthcare reviewing patient records and clinical guidelines simultaneously — this is genuinely transformational.

**Feature four: Automatic caching.** This one sounds technical but the business implication is significant. Claude's pricing is based on tokens — the more text it processes, the more you pay. Before this, if your system prompt was ten thousand words, you paid for those ten thousand words on every single message. With automatic caching, that context is cached after the first request. Every follow-up message reuses the cache. Cost reduction: ninety percent on cached content.

**Feature five — and this one has a deadline.** Claude Sonnet 4 and Claude Opus 4 are deprecated. They stop working entirely on June fifteenth. If you have any code or agents using the model strings 'claude-sonnet-4' or 'claude-opus-4' — you need to update them to the 4.6 versions before that date. If you don't, they'll start returning errors. I'll show you the exact search to run in a moment."

---

### [5:00–7:00] THE INSIGHT

*[Slower. More deliberate. Your intellectual contribution.]*

"Here's the pattern I want you to take away from all five of these features — because individually they're interesting, but together they're pointing at something important.

The shift is from AI as a tool to AI as a workforce.

A tool is something you pick up, use, and put down. A workforce runs whether you're there or not. The distinction seems subtle but it changes everything about how you plan for AI.

When I run my Ghost SDR agent — the system that finds high-intent prospects and writes personalised cold emails — it now runs on Managed Agents infrastructure. Monday eight AM, it starts. By the time I sit down at my desk, the week's outreach batch is waiting for my review. I didn't trigger it. I didn't supervise it. I just got the output.

When I run a compliance review for a financial services client, the Advisor Tool means the output is reviewed by an Opus 4.6 strategist even though most of the work was done by a Haiku 4.5 executor. The client gets partner-level quality. I charge accordingly.

The practitioners who are winning with AI in 2026 are not the ones who use it most. They're the ones who've built the systems so it runs correctly without them. That's what this month's releases enable.

Nate B. Jones put it this way recently — and I think this is exactly right — 'The compounding gap between people who use AI as a tool and people who use AI as a workforce widens every month.' April 2026 made the workforce model significantly easier to build."

---

### [7:00–9:00] YOUR EXAMPLE

*[Show your actual setup. Make it specific.]*

"Let me show you what this looks like in practice — because I think a live example is worth more than any explanation.

*[Show SAKURA_HQ Asset Map tab]*

This is my asset map. Every commercial product I've built scored across five dimensions — whether I use it myself, whether I have a demo, whether there's a teaching module, whether I've spoken about it, whether I'm selling it.

The Ghost SDR agent — the one that runs every Monday morning — that runs on Managed Agents now. It doesn't need my laptop on. It uses the Advisor Tool architecture: Haiku 4.5 qualifies and personalises the leads, Sonnet 4.6 reviews the output for tone and accuracy. I get a batch file every Monday with qualified prospects and personalised emails, ready for me to review and send.

*[Open terminal, show compliance auditor]*

This is the compliance auditor. One command, it reviews any contract against FCA and GDPR requirements in eight minutes. I'm migrating this to a managed agent session this week — so instead of running it from my terminal, clients will trigger it from a simple web interface and the results appear in their folder.

The model I'm using for that is claude-sonnet-4-6 — not sonnet-4, which gets retired in June. I've already updated all my model strings. I'd recommend you check yours too.

The combined effect: I have agents running that cost a fraction of what they cost six months ago, with output quality that's improved, and they run without my supervision. That's the compound effect of these releases."

---

### [9:00–10:00] TAKEAWAY

*[Direct. One action. Eye contact.]*

"One thing from this today.

If you have any code or agents using Claude — go check your model strings. Search your files for 'claude-sonnet-4-20250514' or 'claude-opus-4-20250514'. If you find them, replace them with 'claude-sonnet-4-6' and 'claude-opus-4-6' before June fifteenth.

That's thirty seconds of work that prevents a production outage in two months.

If you don't have code yet but you're thinking about building — Managed Agents is where I'd start. You don't need to build the infrastructure yourself. You define the agent, Anthropic runs it. The barrier to building a production-grade agent just dropped significantly.

Next week I'm going to show you how I set up a client's compliance auditor as a managed agent — from zero to running in under an hour. If you want to see the exact setup, link in the bio.

And if you want to run the update check on your own systems right now — the command is in the description."

---

*[STOP RECORDING]*

---

## POST-RECORDING CHECKLIST
- [ ] Upload to Loom → copy URL
- [ ] LinkedIn post: "Anthropic shipped 5 things this month. Here's what actually matters:"
- [ ] Add to COACHING/CURRICULA/CLAUDE_UPDATES/ in ARMOURY/INDEX.md
- [ ] Send to clients/cohort members who need to migrate model strings

---

## LINKEDIN POST (Copy after recording)

```
Anthropic shipped 5 things in April 2026. Here's what actually matters:

1. Managed Agents — your agent runs in the cloud without your laptop. You walk away, it finishes. [VIDEO LINK]

2. Advisor Tool — fast cheap model executes, smart expensive model advises. Expert quality, fraction of the cost.

3. 1M context GA — feed your entire document library into one session. No config.

4. Auto caching — 90% cost reduction on repeated context. One line of code.

5. Model deprecation deadline — update your code before June 15 or it breaks.

The pattern: AI is moving from tool to workforce. This month's releases are the infrastructure that makes that real.

Two-minute walkthrough above. And yes — I'm already running the first three in production.
```

---

## SPEAKING POINTS INDEX (For Future Episodes & Talks)

**On Managed Agents:**
- "Your agent runs in Anthropic's cloud. Not your laptop. Not your server. Their infrastructure."
- "The birthday party principle: you walk away, the work continues."
- "Define it once, run it forever. That's the managed agent model."

**On Advisor Tool:**
- "Two-model architecture: fast model does the work, smart model reviews the judgment calls."
- "Ninety-five percent of tokens at Haiku prices. Five percent at Opus prices. Near-Opus output."
- "We use a senior-junior architecture. Junior drafts, senior reviews. Same principle."

**On 1M Context:**
- "Feed your entire data room into one session. No special access, no extra config."
- "For due diligence, this is transformational. Stop sampling, start reading everything."

**On Economics of AI in 2026:**
- "Every feature this quarter reduces cost or increases quality. Usually both."
- "The compliance audit that cost £50/run in 2025 costs £2/run in 2026 with better output."
- "The practitioner advantage compounds. Early adopters widen the gap every month."

**Credibility anchors (use these sparingly):**
- "I run thirteen production agents across FS, healthcare, and consulting."
- "The clients I deliver to manage assets in the hundreds of millions."
- "I've been building on Claude since the earliest API access."
