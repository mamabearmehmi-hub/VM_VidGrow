# 6-Week Second-Brain Agent Bootcamp

**Pillar:** Building AI Agents (Pillar 1) + AI Consulting Practice (Pillar 6 upsell)  
**Format:** Async learning modules + weekly live group demos + hands-on builds  
**Outcome:** Students ship a production-ready agent with full second-brain stack; can pitch this as a service to clients  
**Price Point:** £2,500 for 6 weeks (group) or £5k (1:1)

---

## MODULE 1: Second-Brain Foundations (Weeks 1–2)

### Week 1: Why Agents Forget (& How to Fix It)

**Learning Objectives:**
- Understand why most agents degrade over time
- See how ICM's 4-layer architecture solves agent amnesia
- Map your first CLAUDE.md file

**Async Content:**
- Video: "Agent Amnesia: Why Your AI Breaks" (8 min)
  - Problem: agents deployed, then break when conditions change
  - Cause: no persistent memory, no documented constraints
  - Solution: CLAUDE.md = agent's second brain
- Article: "Nick Arena's Advanced Constraint Design" (10-min read)
  - Why agents need to know their own boundaries
  - How context mode works
  - Examples from production agents
- Interactive tutorial: "Build Your First CLAUDE.md" (30 min)
  - Template with 4 sections: Identity, Stage, Reference, Constraints
  - Fillable form (no code)
  - Sample outputs (consulting agent, trading agent, compliance agent)

**Live Demo (Thursday, 6pm UK):**
- V walks through her own CLAUDE.md (coaching-pipeline agent)
  - Shows each section in real file
  - Explains why each decision matters
  - "Here's where I store my teaching voice"
  - "Here's where I store my guardrails"
- Q&A: Students ask about their specific agent types
- Recording available in Slack

**Assignment (Due Sunday):**
- Write your agent's CLAUDE.md v1
  - Persona: Who is this agent? (1–2 sentences)
  - Stage: What phase of work? (Ingest/Enrich/Score/Report)
  - Reference: What knowledge does it need? (list 3–5 files/APIs)
  - Constraints: What will it NOT do? (3–5 guardrails)
- Share in Slack #bootcamp thread
- V provides written feedback by Wednesday

**Community Wins This Week:**
- "I realized my agent has no documented constraints—fixing that now"
- "CLAUDE.md makes my agent's purpose clear to new engineers"

---

### Week 2: Making Logic Visible (code-review-graph)

**Learning Objectives:**
- Use code-review-graph to visualize agent architecture
- Understand why visibility prevents bugs
- Create your first architecture diagram

**Async Content:**
- Video: "From Black Box to Transparent Agent" (10 min)
  - How code-review-graph works
  - What makes a good architecture diagram
  - Reading a dependency map
- Tool Deep Dive: code-review-graph walkthrough (15 min)
  - Install & run on example agent
  - Interpret the output (nodes = stages, edges = data flow)
  - When to use code-review-graph vs. manual diagrams
- Case Study: "How [Client Name] Debugged Their Agent in 2 Hours" (5 min)
  - Before: agent timing out, no idea why
  - After: code-review-graph showed bottleneck in Stage 2
  - Fix: 2-line change, saved 20 hours of debugging

**Live Demo (Thursday, 6pm UK):**
- V runs code-review-graph on ConsultOS agent live
  - Shows the code → shows the output
  - Walks through: "Stage 1 fetches this, Stage 2 enriches with this, Stage 3 makes decisions"
  - Points to: "This dependency is critical. If it breaks, everything breaks."
- Students ask: "What if my agent is simpler?" "What if it's more complex?"
- Real-time Q&A

**Assignment (Due Sunday):**
- Run code-review-graph on your own agent code (or example code provided)
- Create a visual diagram (can be screenshot of code-review-graph output OR Figma sketch)
- Write 1–2 sentences: "If this breaks, what cascades?"
- Add diagram to your project folder
- Share screenshot in #bootcamp

**Community Wins This Week:**
- "I didn't realize how many hidden dependencies my agent has"
- "Now I can explain to my team in 10 seconds what would break if we changed X"

---

## MODULE 2: Organizing Knowledge (Weeks 3–4)

### Week 3: Mapping Your Workspace (gitnexus + graphify)

**Learning Objectives:**
- Understand how agents depend on each other
- Use gitnexus to find hidden coupling
- Create visual knowledge maps with graphify

**Async Content:**
- Video: "Workspace as Ecosystem" (12 min)
  - Why single agents fail: they need context
  - How gitnexus maps dependencies
  - Risk identification: what breaks if X goes down?
- Tool Walkthrough: gitnexus (10 min)
  - Install npx gitnexus
  - Run on your agent folder
  - Read the dependency report
- Tool Walkthrough: graphify (12 min)
  - Turn structured data into knowledge graphs
  - Visual queries: "Show me everything that depends on X"
  - Why this matters for client handover
- Article: "Building Auditable AI Systems" (8-min read)
  - FCA perspective: regulators need to see dependencies
  - SOX perspective: auditors need to understand control flow
  - Best practice: map before you deploy

**Live Demo (Thursday, 6pm UK):**
- V runs gitnexus on JARVIS_HQ workspace
  - "Here's my full agent ecosystem"
  - Points to: "If CLAUDE.md breaks, everything breaks. It's P0."
  - Points to: "If coaching-pipeline breaks, website-builder-agent still works. Safe to change."
- V uses graphify to visualize: "What depends on skill-creator?"
- Then: "This is what I show clients: 'Here's what we're building, here's what could break, here's how we prevent it.'"

**Assignment (Due Sunday):**
- Map your agent's dependencies using gitnexus
- Create a graphify visualization (or simple diagram showing: "If X breaks, Y and Z fail")
- Write a 1-page risk map: P0 (must not break), P1 (hurts), P2 (annoying)
- Share in #bootcamp

**Community Wins This Week:**
- "I just realized our agents are too tightly coupled. Time to refactor."
- "This dependency map is my new favorite documentation"

---

### Week 4: Memory & Learning (claude-mem)

**Learning Objectives:**
- Build a persistent decision history
- Query your own knowledge using semantic search
- Teach agents to learn from experience

**Async Content:**
- Video: "Agents That Remember" (10 min)
  - Problem: same question, same wrong answer, every time
  - Solution: persistent memory + semantic search
  - How claude-mem works (in plain English)
- Tutorial: "Building Your Agent's Memory" (20 min)
  - Decision logging: what format works best
  - Semantic search: how to ask your agent what it learned
  - Integration: how to wire memory into your agent pipeline
- Case Study: "The Compliance Agent That Learned the Rules" (8 min)
  - First month: 40 escalations per week
  - Month 3: 8 escalations per week (learned patterns)
  - Mechanism: every escalation went into claude-mem, agent queries it now

**Live Demo (Thursday, 6pm UK):**
- V shows her claude-mem coaching decisions
  - "When to teach ICM vs. when to teach specific tool" (decision log)
  - "Price point for retainer vs. project" (pricing rules)
  - "What constitutes 'agent production-ready'" (QA criteria)
- Semantic search: "What did we learn about teaching timing?"
  - Agent returns: "Live demos work better than recorded, teaching with hands-on is 3x better engagement"
- V explains: "I don't memorize this. My second brain does. When I design the next course, claude-mem reminds me."
- Q&A: "How do I populate this?" "What format works best?"

**Assignment (Due Sunday):**
- Create a claude-mem decision log for your agent (5–10 decisions)
  - Format: "Decision: [What should we optimize for?]"
  - Example: "Decision: Escalate if confidence < 85%"
  - Example: "Decision: Prefer speed over accuracy for real-time scenarios"
  - Example: "Learned: Pattern X happens 60% of the time after Y"
- Practice semantic search: "Ask your memory 3 questions and show the answers"
- Bring this to Week 5 (you'll integrate it into your final agent)

**Community Wins This Week:**
- "Our agent stops making the same mistakes now"
- "Memory changed how I think about agent design"

---

## MODULE 3: Systematizing Knowledge (Weeks 5–6)

### Week 5: Skills as Products (skill-creator)

**Learning Objectives:**
- Turn agent logic into reusable, saleable skills
- Understand the margin model (1 skill = £500–2k value)
- Create your first professional skill

**Async Content:**
- Video: "Skills Are Products" (12 min)
  - What makes a skill vs. just code
  - When to extract a skill (pattern happens 2x+ = extract)
  - Skill-creator walkthrough
- Business Context: "Why Skills Matter" (10-min read)
  - Skill pricing: £500 for simple, £2k for complex
  - Recurring revenue: "skill-of-the-quarter" upsell
  - Example: V's 6 coaching pillars = 6 potential skills (£12k ACV if sold separately)
- Tutorial: "Building Your First Skill" (30 min)
  - Skill anatomy: SKILL.md + implementation + tests
  - Structure: Title, what it does, when to use it, cost, preview
  - Example walkthrough: audit-compliance-decisions skill
- Case Study: "How [Client] Created 8 Skills in 3 Months" (8 min)
  - Started with 1 agent, extracted patterns
  - Built library of reusable logic
  - Competitive moat: clients can't easily replicate

**Live Demo (Thursday, 6pm UK):**
- V shows skill-creator in action
  - Takes a function from her coaching-pipeline agent
  - Scaffolds it into a reusable skill
  - Adds documentation, pricing, examples
  - "This is now saleable as a standalone product"
- Shows her skill catalog
  - Which skills get most adoption
  - Which skills have highest price
  - How to update skills based on usage
- Business side: "If your client buys a £2k agent, then buys 4 skills at £500 each, you've just doubled your LTV"

**Assignment (Due Sunday):**
- Extract 1 skill from your agent
  - What pattern does your agent solve repeatedly?
  - Can someone else use this logic?
  - Document it using skill-creator
- Price it (£500–2k, justify your price)
- Get feedback from 1 peer in Slack
- Iterate based on feedback

**Community Wins This Week:**
- "I didn't realize how much value was hiding in my agent's logic"
- "Skills give me a recurring revenue model I didn't have before"

---

### Week 6: Integration & Launch (Capstone)

**Learning Objectives:**
- Wire all 5 tools together into a production system
- Create a client-ready delivery package
- Pitch your second-brain offering to a prospect

**Async Content:**
- Checklist: "Second-Brain Readiness" (10 min)
  - CLAUDE.md: ✅ Complete, reviewed
  - code-review-graph: ✅ Diagram created, added to docs
  - gitnexus: ✅ Risk map documented
  - claude-mem: ✅ Decision log populated
  - skill-creator: ✅ 1+ skills extracted
  - Bonus: canvas-design visuals for each
- Template: "Client Handover Package"
  - README.md (how to use the agent)
  - CLAUDE.md (agent's second brain)
  - Architecture diagram (code-review-graph output)
  - Risk map (gitnexus analysis)
  - Decision memory (claude-mem starter file)
  - Skills library (skill-creator catalog)
  - Demo (offline mode working)
- Video: "Selling Second-Brain Services" (12 min)
  - Cold DM script (3 versions)
  - How to position it (not "better agent," but "learning agent")
  - Pricing: retainer model (£1.5–3k/month)
  - Sales calculator walk-through (to show prospect ROI)

**Live Demo / Workshop (Thursday–Friday, 2-hour group session):**
- Each student does a 5-min pitch
  - "Here's my agent, here's how I'm adding a second brain, here's what the client gets"
- V provides feedback on 3 pitches live
  - Positioning: Is it clear why this matters?
  - Pricing: Does it map to ROI?
  - Delivery: Can you actually build this?
- Group Q&A: "I'm nervous about selling this service"
- Closing: "You now have everything. Go sell."

**Capstone Assignment (Due End of Week 6):**
- **Deliverable 1: Client Handover Package** (all 5 tools integrated)
  - Folder structure complete
  - All documentation in place
  - Agent runs in demo mode without secrets
  - V reviews, signs off

- **Deliverable 2: Pitch Deck** (5 slides)
  - Slide 1: Problem (Why agents degrade)
  - Slide 2: Solution (Your second-brain approach)
  - Slide 3: Architecture (code-review-graph + claude-mem + skills)
  - Slide 4: ROI (time saved, cost reduction, innovation unlocked)
  - Slide 5: Pricing & Next Steps

- **Deliverable 3: Loom Demo** (5 min)
  - Using your own agent as example
  - Walk prospect through: CLAUDE.md → code-review-graph → memory → skills
  - Pitch: "This is what we build for clients"

- **Deliverable 4: Cold DM Campaign** (3 prospects)
  - Send to 3 prospects using scripts from Week 6 materials
  - Track responses
  - Share in #bootcamp (for accountability + group energy)

**Community Wins (Final Week):**
- "I just closed my first second-brain agent engagement!"
- "My client loved the architecture visibility"
- "Skills extraction opened up an entire retainer stream I didn't have"

---

## Pricing & Upsells

### Bootcamp Tier (6 weeks)
- **Price:** £2,500 (group) / £5,000 (1:1)
- **Includes:** All modules, live demos, 1:1 feedback on assignments, access to Slack community for 6 months
- **Upsell 1:** "Professional Certification" (£500) — completed all 6 capstone deliverables, V signs off
- **Upsell 2:** "Client Campaign Support" (£1k/month) — V reviews your first 10 client pitches, optimizes

### VIP Tier (For participants who want to build client businesses)
- **Price:** £15,000 (6 weeks + 3-month retainer support)
- **Includes:** All bootcamp + monthly strategy calls with V + done-for-you first client engagement (template + review, you deliver)
- **Outcome:** Ship first paid client engagement; V helps you nail it

### Corporate Training (For teams)
- **Price:** £25k base + £5k per additional participant
- **Format:** Same 6 weeks, delivered at company + customized to their tech stack
- **Outcome:** Entire team ships agents with second-brain stack; knowledge stays inside your company

---

## Success Metrics (What "Good" Looks Like)

By end of Week 6, you should have:
- ✅ CLAUDE.md that is 1:1 with your agent's actual behavior
- ✅ code-review-graph diagram that explains your agent to a junior engineer in 5 min
- ✅ gitnexus map showing what breaks if any component fails
- ✅ claude-mem populated with 5+ decisions your agent has made
- ✅ 1+ reusable skills extracted and priced
- ✅ Client handover package that looks professional + is ready to ship
- ✅ Loom demo that you're proud to share
- ✅ Cold DM campaign live (emails sent, tracking responses)

---

## Teaching Philosophy

**Not just theory.** Every module has: async content (you learn) + live demo (you see it working) + hands-on assignment (you build).

**Your agent is the curriculum.** You don't learn on examples. You learn on your own agent, so you ship something real by Week 6.

**Community over isolation.** Slack #bootcamp is active. You share your work, get peer feedback, see what others are building. Accountability + inspiration.

**Margin mindset.** By Week 6, you're not just a better engineer. You're thinking like a consultant. How to price. How to sell. How to retain clients. How to extract IP.

---

## Contact & Support

- **Slack:** #bootcamp (async, 24h response)
- **Office Hours:** Thursdays 5–7pm UK (optional, drop-in)
- **Escalations:** Direct message V for career / mindset questions
- **Post-Bootcamp:** Community access continues for 6 months; mentorship available (additional fee)
