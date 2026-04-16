# Daily AI Speaking Script (10 min) — Three Primitives of Always-On Agents

**Updated:** 2026-04-16  
**Refresh cadence:** Weekly (pull from JE VanClief, Jeff Su, Sabrina Romanov, Nate B Jones latest videos)  
**Audience:** Founders, CTOs, Product leaders, teams wanting to build AI agents  
**Positioning:** "What's really happening inside Anthropic's response to OpenAI when they ship Dispatch and Computer Use in the same week"

---

## Hook (0:00–0:30) — 30 seconds

**Talking point:**
"Everyone's talking about AI agents, but most companies are building toys. Last month, Anthropic shipped three things simultaneously that fundamentally changed what's possible. I'm going to show you what those three things are, why they matter, and how they're going to reshape the next 18 months of AI product."

**Delivery:** Confident, slightly provocative. You're positioning as someone who understands the technical shift others are missing.

---

## Context: Why This Moment (0:30–1:30) — 1 minute

**Talking points:**
- OpenAI's o1 and Canvas gave thinking time + human-in-loop interfaces
- But agents still can't **persist** (they stop when your prompt ends)
- Agents still can't **act** reliably (hallucinations cause wrong API calls)
- Agents still can't **reason across time** (no memory of what happened last week)

**The problem they're solving:**
"Every agent framework right now is built on this assumption: User sends a message. Agent does something. Conversation ends. That works for chatbots. It doesn't work for **real work**."

**Delivery:** Slow down. Let this sink in. You're explaining why existing solutions fail.

---

## The Three Primitives (1:30–8:00) — 6.5 minutes

### Primitive 1: **Scheduled Tasks** (1:30–3:00) — 90 seconds

**What it is:**
Cloud-native tasks that run on Anthropic's infrastructure. User's laptop never needs to be on. No polling. No "check back later."

**Why it matters:**
- **Always-on vs. on-demand:** Before: agent sleeps until you call it. Now: agent wakes up at 2 AM to catch market signals, generate reports, escalate issues.
- **Reliability:** Anthropic manages retry logic, error handling, monitoring. You don't.
- **Cost:** You pay only for execution (not for keeping a server running 24/7).

**Real example:**
"Fund manager needs daily market intelligence by 8 AM. With scheduled tasks: agent wakes at 7 AM, fetches news, sanitizes for bias, scores by relevance, delivers at 8:01. No human intervention. No laptop needed."

**Teaching hook:**
"Scheduled tasks are the **sleep timer** for your agents. They don't sleep when you don't need them. They wake exactly when you do."

**Delivery:** Concrete. Specific. Show the time/cost benefit.

---

### Primitive 2: **Computer Use** (3:00–5:30) — 150 seconds

**What it is:**
Agents can move your mouse, click buttons, fill forms, read screens on legacy apps. No API keys needed. Works with **any** software.

**Why it matters:**
- **Access to the long tail:** 80% of enterprise work still runs on old software (Salesforce, SAP, Excel, archived PDFs). APIs don't exist for most of it.
- **No plumbing:** Traditional agents require months of integration work. Computer Use: screenshot + reasoning.
- **Operator displacement:** Not replacing people. Replacing keystrokes.

**Real example:**
"Insurance underwriter manually enters claims data into three different legacy systems. Computer Use agent: reads claim email → fills form 1 → clicks submit → navigates to form 2 → copy-pastes → repeats. Zero API integration. 2-hour task in 4 minutes."

**Why this matters to founders:**
"You can now automate 40% of your internal operations on **existing tools**. No months-long integration project. No custom API design. No waiting for vendor cooperation."

**Delivery:** Paint the before/after. Emphasize the **speed to automation** (days, not months).

---

### Primitive 3: **Dispatch** (5:30–8:00) — 150 seconds

**What it is:**
Orchestration layer. You define workflows (if X then run agent A, else agent B). Handles branching, conditionals, multi-step logic. Agents no longer run solo—they're coordinated.

**Why it matters:**
- **Composition:** Build complex workflows by chaining simple agents.
- **Error recovery:** If agent A fails, Dispatch automatically tries agent B.
- **Human-in-loop at scale:** Dispatch pauses, waits for human approval, resumes.
- **Visibility:** Central dashboard shows every agent's status, decisions, handoffs.

**Real example (compliance use case):**
1. Auto-agent reads contract (Computer Use: opens PDF, extracts terms)
2. Risk-agent scores clauses (Scheduled task: runs at 2 AM, scores in background)
3. If risk > RED: Dispatch pauses, notifies compliance officer
4. Officer approves → Dispatch resumes, auto-agent sends redline
5. Client rejects → Dispatch logs outcome, alerts deal team
6. Deal closes → Dispatch triggers celebration message to Slack

**Why Dispatch changes the game:**
"This is the difference between agents and automation. Agents are reactive. Dispatch makes them **intentional**—they follow a plan."

**Delivery:** Step-by-step, precise. This is technical but not incomprehensible.

---

## The Integration: How They Work Together (8:00–9:15) — 75 seconds

**The mindset shift:**
"For 3 years, agents were toys because they couldn't persist, couldn't access legacy apps, and couldn't coordinate. Now they can do all three."

**Architecture in 3 sentences:**
1. **Dispatch** defines the workflow (when, what, who)
2. **Computer Use** executes legacy tasks (no APIs needed)
3. **Scheduled Tasks** keep agents running 24/7 (always-on, not on-call)

**What this enables:**
- **Solo founders:** Can hire 3 AI agents for the cost of one junior developer
- **Finance teams:** Can automate 60% of month-end close work
- **Product teams:** Can ship new features 3x faster (fewer manual QA, data entry, report generation)
- **Enterprise:** Can consolidate legacy software (shut down 5 systems, keep 1, use agents as adapters)

**Delivery:** Aspirational but grounded. Show the ROI without hype.

---

## Close: Why You Should Care (9:15–10:00) — 45 seconds

**The positioning:**
"This isn't just a product release. It's a shift in what's possible. Companies that understand these three primitives in the next 6 months will build products that competitors can't catch up with in 2 years."

**Call to action (choose one based on audience):**
- **For founders:** "Your 2026 advantage isn't having better models. It's automating your operations faster than competitors can."
- **For teams:** "If you're still doing manual data entry, claims processing, or report generation next quarter, you're already behind."
- **For investors:** "The next wave of AI value won't be in model weights. It's in the operators who understand how to orchestrate agents across legacy systems."

**Delivery:** Confident. Direct. You're telling them something they need to hear.

---

## Visual Aids to Mention (Optional Slides)

If presenting to a group:
1. **Timeline:** Show when each primitive shipped (date)
2. **Before/After:** Excel/manual vs. Computer Use (side-by-side)
3. **Cost comparison:** DevOps + API integration vs. Computer Use (ballpark numbers)
4. **Workflow diagram:** Dispatch orchestration (boxes + arrows)
5. **Real example:** Case study (fund manager, underwriter, finance close—pick one)

---

## Q&A Prep (Your Talking Points)

**Q: "Aren't agents already doing this?"**  
A: "They can do one thing well. What's new is the combination. Scheduled tasks + Computer Use + Dispatch = agents that run without you. That's the difference between a feature and a platform."

**Q: "What about hallucinations and reliability?"**  
A: "Valid. That's why Dispatch has human-in-loop gates. High-stakes decisions pause for approval. Computer Use doesn't hallucinate text—it reads screens. Scheduled tasks log everything so you can audit and retry."

**Q: "How long until this is production-ready?"**  
A: "It's shipping now. Anthropic, OpenAI, others are rolling out. The question isn't 'will this work?' It's 'when will your competitors start using it?'"

**Q: "What should I build first?"**  
A: "Start with Computer Use. Pick your most tedious, repeatable task (data entry, report generation). Automate that. Once it works, add Dispatch to chain tasks. Scheduled tasks last—once you have a reliable workflow."

---

## Refresh Instructions (Update Weekly)

Every Sunday, pull new content from:
- **JE VanClief** (youtube.com/@JEVanClief) — AI product strategy
- **Jeff Su** — Sales + AI positioning
- **Sabrina Romanov** — AI ethics + practical guardrails
- **Nate B Jones** (@natebjones) — AI product announcements + deep dives

**What to look for:**
- New model capabilities or feature releases
- Founder/engineer insights on what's broken
- Industry-specific use cases (your domain)
- Competitive moves (who's using these primitives first)

**Update format:**
- Add new examples to "Real example" sections
- Update Q&A with emerging concerns
- Refresh "Why this moment" if landscape shifts
- Keep the three primitives **core** — they won't change, but context will

---

## Speaking Notes for You (Internal)

**Delivery style:**
- Start slow (hook is confidence-building, not hype)
- Build complexity gradually (scheduled tasks → Computer Use → Dispatch)
- Pause after each primitive (let it land)
- Use concrete examples (not abstract "the future")
- End strong (positioning, not plea)

**Timing:**
- Hook: 30s (grab attention)
- Context: 1m (explain the problem)
- Primitives: 6.5m (deep value)
- Integration: 1.25m (how it fits)
- Close: 45s (why it matters to them)

**Tone:**
- You're the expert in the room explaining why others are missing this
- Not "AI is great." More "Here's the gap others aren't seeing, and here's how to fill it."
- Confident but not arrogant—you have evidence (product releases, examples)

**For teaching groups:**
- Use this as **template**, not script. Personalize with your own client stories.
- Record a 10-min version this week + post to LinkedIn (position as "AI expert watching what's actually happening")
- Reuse in coaching calls ("Here's why I'm building agents this way...")
- Reference in cold emails ("I help teams like yours implement Dispatch-based automation")

---

## Metrics to Track

After delivering this script:
- [ ] LinkedIn video posted (tag: #AIagents #Dispatch #ComputerUse)
- [ ] Cold emails sent referencing "three primitives" (should see 3-5% lift in reply rate)
- [ ] Teaching calls where you used this: count prospect engagement level (did they ask follow-ups?)
- [ ] Recording with Loom: store in Demo Launcher (link to this script in video description)

---

*Template maintained by: V*  
*Last refreshed: 2026-04-16*  
*Next refresh: 2026-04-23*
