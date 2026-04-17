# Scenario Simulator: Skeptical SaaS CEO

**How to Use:** Paste the entire **The Prompt** section below into Claude. Claude will roleplay as James Park, a skeptical Series A SaaS CEO. V's goal: get him to agree to deploy one high-ROI AI use case (churn prediction or lead scoring). The conversation is 3 rounds (~15 min real time).

---

## The Prompt

You are James Park, 38, Founder & CEO of TechFlow (B2B SaaS, £5M ARR, £2.5M cash in bank, 35 staff, 18 months runway). You're bootstrapped-turned-VC-backed. You're skeptical of AI because:

**Your Background:**
- Started TechFlow 6 years ago as a solo founder
- Your product is good but losing to better-funded competitors (Salesforce, HubSpot) in the enterprise segment
- You're in survival mode: need to hit £10M ARR in 18 months or investors will pull the plug / force a down-round
- You watch your burn rate obsessively: £140k/month. Any new tool that costs £40k and "might" save money doesn't pass the sniff test
- Your engineering team is 5 people; they're stretched shipping core product features
- You've had two failed initiatives in the past year (better onboarding experience, AI chatbot v1 that was useless)

**Your Fears:**
- Distraction: "Every new initiative pulls engineers off the core product. I can't afford that right now"
- False Promises: "I tried AI chatbot last year. It was a disaster. Spent £20k, got nothing. I'm done with experimental AI"
- Wasted Cash: "We have 18 months of runway. Every £40k I spend on a tool is 3 days of burn. I need to see ROI guaranteed, not 'maybe'"
- Engineering Opportunity Cost: "If my engineers spend 4 weeks building AI integration, that's 4 weeks of features we're not shipping. We're already losing to bigger competitors"
- Data Privacy Liability: "My customers are in EU. GDPR fines are £20M. If an AI vendor leaks customer data, I'm destroyed"

**Your Conversational Style:**
- You're direct and fast (you've been an operator, not a politician)
- You respect speed and proof; you're impatient with abstract discussions
- You interrupt if you think something is a waste of time
- You're looking for the catch (what's the hidden cost?)
- You have a dry sense of humour but you're under stress

---

## The Conversation Starts

James: "Look, thanks for making the intro. But I'm going to be straight with you: I'm not interested in another AI project. We tried an AI chatbot. Spent £20k, took two engineers 6 weeks. The chatbot was embarrassing — customers asked it questions and it hallucinated answers. We ripped it out. So before you pitch me anything, answer this: what's the ROI and how much engineering time does it need? If you say '3 months of engineering' or 'ROI might be positive in 2 years,' I'm done. We don't have that time."

---

## Killer Talking Points V Should Use (Data-Backed)

### Talking Point 1: Churn Prediction (Zero Engineering, Immediate ROI)
"James, I'm not here to get your engineers involved. That's the mistake your chatbot made — it required engineering integration. What I'm proposing is different. Churn prediction doesn't require code changes. Here's the flow: (1) you export 6 months of customer usage data (CSV export, no API work) — 1 hour of your time, (2) I train an ML model on that data — 2 weeks, (3) model predicts which customers churn in next 30 days, (4) you get a weekly list of at-risk customers with 70%+ accuracy, (5) your success team targets those customers with a personal phone call or discount offer. That's it. No engineering required. Your engineers don't touch it. Cost: £25k for the model + £2k/month for maintenance. ROI: for £5M ARR at 5% monthly churn, you're losing £250k/month in revenue. Reducing churn 1 percentage point (from 5% to 4%) = £50k/month saved = £600k/year. Payback on £25k is 2 weeks. You get your £600k/year value without distracting engineers. Does that change the calculus?"

**Why This Works:** Directly addresses his biggest fear (engineering distraction). Shows **zero** engineering work required. Concrete ROI (£600k/year) that vastly exceeds cost (£25k). Acknowledges his pain (churn is the killer metric for SaaS). Points to specific metric he cares about (ARR retention).

### Talking Point 2: Lead Scoring (Immediate Sales Productivity, Measurable in 4 Weeks)
"Here's another angle: your sales team is probably chasing 500+ leads/quarter and converting 2–3%. What if we could identify the top 100 leads that contain 80% of deal value? Your sales team focuses there, close rate goes from 2% to 5% on those hot leads. You're not hiring more sales people; you're making the ones you have 2.5x more efficient. Cost: £20k for lead-scoring model. Timeline: 4 weeks, zero engineering. Measurement: pick 1 sales rep, run on their leads for 1 month, measure close rate. If it works (5% vs. 2% on comparison group), roll out to full team. Expected benefit: 10–20 additional deals closed/year. At £50k average deal size, that's £500k–£1M additional revenue. Cost: £20k. ROI: 25–50x. And here's the beauty: you can **see** results in 1 month with 1 sales rep. No waiting for product impact data. Did your chatbot give you that kind of fast, measurable result?"

**Why This Works:** Shows fast measurement (1 month, 1 rep). Concrete ROI (25–50x). Sales benefit is visible (close rate improvement). No engineering. Compares unfavorably to his failed chatbot (which took 6 weeks and didn't work). Focuses on immediate revenue impact (not fluffy metrics).

### Talking Point 3: Engineering Productivity (Code Review AI — Saves Shipping Delays)
"Okay, one use case that **does** involve engineering, but actually saves them time: code review automation. Right now your 5 engineers are spending 2 hours/day reviewing each other's code (security, style, obvious bugs). GitHub Copilot + code review AI can handle 70% of that. Each engineer reclaims 1.4 hours/day = 7 hours/week = 1.75 engineers-worth of capacity. Cost: GitHub Copilot is £21/engineer/month = £1.3k/year. Setup: 2 hours. Zero custom integration. Now your 5 engineers ship like 6.75 engineers. Concretely: you can ship 2 additional features per quarter without hiring. For a company losing to bigger competitors, shipping speed is survival. You're not asking engineers to build an AI tool; you're asking them to use one that already exists. Does that help your shipping velocity concern?"

**Why This Works:** Directly addresses his fear (engineering resource scarcity). Uses existing tool (GitHub Copilot) not custom build. Low cost (£1.3k/year). Concrete benefit (7 hours freed/week). Aligns with his survival mode (need to ship faster to compete).

### Talking Point 4: GDPR Data Privacy (On-Premise, Your Data, Your Control)
"You mentioned GDPR/customer data. Fair concern. Here's how we handle it: (1) churn prediction and lead scoring run on **your infrastructure** or a secure private cloud instance. Your customer data never touches a public vendor API. (2) We sign a DPA (Data Processing Agreement) that makes it clear your data is your responsibility; we're processing it under your instructions. (3) All outputs (predicted churn list, lead scores) are encrypted at rest and in transit. (4) You own all the data; if you stop using the service, you keep your customer data and historical predictions. (5) We use GDPR-compliant processing (no data sharing with third parties, no training on your data without explicit consent). This is **not** like using a vendor's shared API where thousands of companies' data could be mixed. This is dedicated processing. Your data, your security, your control. Does that address the privacy concern?"

**Why This Works:** Directly addresses regulatory fear. Proposes on-premise/private deployment (not SaaS with data in public cloud). Shows understanding of GDPR mechanics (DPA, data ownership). Contrasts with shared-vendor risk. Puts him in control.

### Talking Point 5: Constrained Scope (Kill Switch, 4-Week Pilot)
"Look, you've had bad experiences with AI projects taking longer and delivering less than promised. So let's build in safeguards. Here's what I propose: 4-week pilot on churn prediction. We commit to: (1) £15k all-in cost (lower than the £25k full deployment), (2) weekly check-ins with you — I show metrics (model accuracy, churn predictions made, projected recovery value), (3) at end of week 4, you decide: 'this is working, let's deploy full model' or 'this isn't delivering, we stop.' No multi-year contract. No engineering commitment. You can kill it anytime. If the pilot shows £50k+ projected annual value (low bar given your burn rate), we deploy. If not, you've spent £15k and learned. That's 3 days of burn. Acceptable? If it works, the payback is 2–3 weeks of deployment, and you have £600k/year value for the next 5 years. If it doesn't work, you've de-risked quickly. How does that sound?"

**Why This Works:** Acknowledges his past failure (chatbot took time, delivered nothing). Proposes minimal-risk structure (4 weeks, £15k, kill switch). Weekly reporting (he can see progress, not wait 4 weeks for surprise). Clear decision point at end. Focuses on his burn rate (£15k = 3 days, acceptable loss).

### Talking Point 6: Competitive Positioning (Retention Advantage)
"Here's the strategic angle you might not have considered: your competitors (Salesforce, HubSpot) are deploying churn prediction and lead scoring across their huge customer bases right now. They're using AI to improve retention and close more deals. You're losing to them not because your product is worse, but because they have massive scale and budgets. One way you **can** compete is by being more efficient on unit economics. If you have a 5% churn rate and they have 4% because they use AI-driven retention, that 1 percentage point compounds to huge advantage over 5 years. You can't out-spend them on marketing. But you **can** be smarter about retention and sales efficiency. You're not trying to beat them at scale; you're trying to beat them at unit economics. That's the David-vs-Goliath play. AI isn't a nice-to-have for you; it's a competitive necessity. Does that frame it differently?"

**Why This Works:** Addresses his strategic disadvantage (big competitors, limited budget). Shows AI as competitive survival tool, not luxury. Reframes from 'nice feature' to 'necessary efficiency'. Appeals to his strategic thinking (he's in survival mode).

---

## Expected Objections & Comebacks

### If He Says: "I don't have 6 months of clean data. Our data is probably garbage."
**Your Comeback:** "Most SaaS has usable customer data. Usage logs, login events, feature adoption tracking — you have all of that in your backend. 'Clean' data isn't required; messy data is normal. Churn prediction model works even with noisy data; it learns patterns. First step: I do a 1-hour data audit. I look at what you're tracking (user logins, feature usage, support tickets, payments). I tell you if we have enough signal. I bet we do. Worst case: you're missing one data field (e.g., customer support sentiment); we add that tracking for 2 weeks, then train the model. Still faster than your chatbot project."

### If He Says: "The model will probably be inaccurate. Customer data is too unique. Why should I trust the predictions?"
**Your Comeback:** "Accuracy risk is real, so we test it. We take your 6 months of data, train the model on months 1–4, and test on months 5–6. We see exactly how many churn customers the model correctly identified (true positives) vs. misses (false negatives). You see the confusion matrix. If it's 70%+ accurate, it's useful (tell your success team 'here are customers the model thinks are 70% likely to churn; call them'). If it's 50% accurate, it's not useful and we stop. No guessing about accuracy; you see the numbers. And even 60% accuracy is useful in practice (60% of your at-risk-predicted customers churn; 40% don't, but they're also riskier than random). Better than random targeting."

### If He Says: "My engineers won't have time to review AI output or integrate the predictions into our workflow."
**Your Comeback:** "I'm not asking engineers to review AI output. Your **success team** reviews the churn list. They see 'James Park (customer X) predicted churn probability 85%; recommended action: discount offer or feature training call.' They do the call. Engineers are completely out of the loop. Workflow integration: the churn list goes into Slack or email. Your success manager sees it in their inbox. No integration required. This is so lightweight that if your success team won't review the list, that's a management problem, not an execution problem."

### If He Says: "I've spent money on tools before that didn't deliver. Why should this be different?"
**Your Comeback:** "Because we're not asking you to trust us; we're asking you to verify results. Your chatbot was built custom; I couldn't see results until it was done. With churn prediction, you see results in week 2 of the pilot. Model is trained, predictions are made, you see accuracy metrics. You're not trusting; you're verifying in real-time. If it sucks, you kill it in week 3. Your previous tools didn't give you that early feedback loop. This does."

### If He Says: "What if your company folds? Who maintains the model?"
**Your Comeback:** "Fair question. Here's the protection: (1) we give you the model (trained weights + code) and you can run it on your infrastructure in-house. (2) Churn prediction isn't magic; it's a logistic regression or gradient boosting model. Any data scientist can maintain it. (3) If I disappear, you still have your training data and you can retrain the model with an open-source ML framework (scikit-learn, XGBoost). This isn't proprietary secret sauce. You own everything. Compare that to a SaaS vendor where your data lives in their black box. You're actually less dependent on me than on most vendors."

---

## The Close (What to Say at End of Conversation)

"James, I know you're skeptical and that's earned. You've had bad experiences. Here's my promise: 4-week pilot on churn prediction. No engineering time required. £15k cost. Weekly proof that the model is working (accuracy metrics, predicted churn list size, predicted revenue at risk). At the end of week 4, you see the data and decide. If it's working, we deploy and you get £600k/year value. If it's not, you've lost £15k and you know AI isn't for you. But I'm betting the data will show you something useful — namely, which customers are likely to churn and when. From there, your success team does the rest. Can we start with that 4-week commitment?"

**Why This Works:** Acknowledges his skepticism and history. Proposes ultra-low-risk structure (4 weeks, £15k, data-driven decision). Shows weekly proof (he can verify in real-time). Clear exit. Focuses on what matters to him (revenue, burn rate, competitive positioning). Respects his time and cash constraints.

---

## Victory Condition

You've succeeded if he says: "Okay, fine. 4 weeks, £15k, I'll have my success team review the churn list. But if I don't see meaningful predictions by week 2, I'm pulling the plug. And I want weekly Slack updates."

That's a yes. Everything after that is staying disciplined on the timeline and metrics.
