# The 60/30/10 Manifesto
## Why Deterministic Architecture Beats Prompt Engineering

**By Vaishali Mehmi, Process Pro AI & Automation Solutions**  
*For distribution to Zylo Solutions clients and workshop participants*

---

### The Problem With How Most People Build AI Systems

Every week, I speak to a business that spent £30,000 on an AI project that "didn't work." When I ask what happened, the answer is always the same: they handed a prompt to a developer, the developer handed that prompt to an LLM, and they called it a system.

It isn't a system. It's a guess wrapped in a user interface.

The failure mode is predictable. The prompt works brilliantly in demos, where the input is clean, the context is familiar, and the questions are polite. Then it hits production: messy PDFs, edge-case queries, documents in formats nobody anticipated, and a compliance officer asking "why did it say that?" Nobody can answer, because the logic lives inside a black box that wasn't designed to be explained.

This is the fundamental flaw in prompt-first thinking: it treats AI as the architecture, rather than as one component within an architecture.

---

### The Insight That Changes Everything

Here is the single most important observation I've made after years of building AI systems for regulated industries:

**Most tasks that look like they require AI do not.**

When you map out a business process — truly map it, task by task, decision by decision — you discover that roughly 60% of the work is mechanical. It's lookups. File parsing. Database queries. Rule-matching. These tasks don't need an LLM; they need a Python script. They're faster, cheaper, and 100% auditable with code.

Another 30% is logic. "If the code matches this pattern, route to this team." "If the amount exceeds this threshold, require a second approval." These are decision trees. State machines. They can be written in code, documented in a spreadsheet, and explained to a compliance officer without a single mention of neural networks.

Only the remaining 10% — the genuine reasoning tasks, the ambiguity resolution, the natural language understanding — actually requires a large language model.

The 60/30/10 framework isn't a theory. It's what you find when you actually audit a workflow.

---

### Why This Matters in Healthcare and Financial Services

In regulated industries, the question isn't "how do we use AI?" It's "how do we use AI and prove it to a regulator?"

An LLM that makes a decision inside a prompt is a liability. There's no audit trail. No explainability. No way to demonstrate to the FCA, to HIPAA, or to a plaintiff's attorney exactly what logic was applied and why.

A deterministic system is different. When 60% of your workflow is code, every decision in that layer is explicit, version-controlled, and testable. When 30% is logic rules, those rules can be documented, reviewed by compliance, and updated without touching the AI. When the 10% AI layer does run, it operates within a context that has been pre-validated — the inputs are clean, the constraints are loaded, and the outputs go to a human before they go anywhere else.

This is what I mean by Interpretable Context Methodology. The context is interpretable because we designed it to be. The AI layer can't hallucinate facts that aren't in the context vault. It can't ignore rules that are enforced at the code layer. It can't send outputs that haven't passed through a human audit checkpoint.

The architecture prevents failure modes that prompt engineering simply cannot prevent.

---

### The Practical Consequence

When you build with 60/30/10, something remarkable happens: you stop arguing about which model to use, and you start having conversations that actually matter.

You can tell a healthcare CFO: "The AI makes recommendations. Your clinician approves them. The approval is logged, timestamped, and attached to the patient record. The AI cannot override the clinician."

You can tell a real estate compliance officer: "Every flagged clause goes to a human before any legal position is taken. The AI's reasoning is logged alongside the human's decision. Your auditor can inspect both."

You can tell a SaaS CEO: "The churn prediction model tells your Customer Success team who is at risk. Your CSM makes the call. The model never reaches out to a customer autonomously."

This isn't just risk management. It's how you build systems that people actually trust and use.

---

### The Architect's Responsibility

The most important word in the title of this document is "Deterministic." Not "AI." Not "Intelligent." Deterministic.

Determinism means: given the same inputs, you always get the same outputs. You can test it. You can audit it. You can explain it. You can defend it.

When I hand a project to Zylo's engineering team, I don't hand them a prompt. I hand them a specification: here is what 60% of this system does in code, here is what the 30% logic layer decides, here is the precise, narrow question the AI is asked, and here is the human checkpoint that catches anything the AI gets wrong.

The AI is not the product. The architecture is the product. The AI is one component — the most powerful, the most expensive, and the one that requires the most careful management.

Build the architecture right, and the AI can't lie to you. Build it wrong, and no amount of prompt engineering will save you.

That is why this methodology exists. And that is what I teach.

---

*Process Pro AI & Automation Solutions | process-pro.ai*  
*For workshop use, client distribution, and Zylo co-delivery*  
*Updated: April 2026*
