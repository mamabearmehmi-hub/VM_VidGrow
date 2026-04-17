# Track 1: Use Case Prioritization Matrix

**Purpose:** Identify & rank 3-5 high-ROI AI opportunities. Completed in Week 1-2 (Session 1-2).

---

## Template: Copy This Into Google Sheets

| Use Case | Problem Solved | Annual Impact (£) | Effort (1-3) | Timeline to MVP (weeks) | Team Ready? | Priority Rank | Owner |
|----------|---|---|---|---|---|---|---|
| | What pain point does this fix? | Cost saved OR revenue generated | 1=low, 2=med, 3=high | How long to working MVP? | Yes/No/Partial | (calculated) | First name |

---

## Example 1: Financial Services Firm (Schroders-like)

| Use Case | Problem Solved | Annual Impact (£) | Effort | Timeline | Team Ready? | Priority | Owner |
|----------|---|---|---|---|---|---|---|
| **Document Intelligence** | Manual contract review takes 2-3 days per deal. Extract key terms, flag risks from 100s of docs/month | £500,000 (ops cost reduction 40%) | 2 | 8 | Yes (legal team) | #1 | Sarah (Operations) |
| **Compliance Monitoring** | Regulatory filings reviewed manually. Miss deadline = £50k fines. Real-time flagging needed. | £200,000 (risk reduction) | 2 | 10 | Partial (data access needed) | #2 | James (Compliance) |
| **Portfolio Analysis** | Analysts spend 20% of time on repetitive valuation checks. | £150,000 (analyst time freed) | 1 | 6 | Yes (data ready) | #3 | Maria (Portfolio) |
| **Customer Service Bot** | Support queue = 2-week response. Chat automation could reduce to 4 hours. | £80,000 (response time + satisfaction) | 1 | 4 | No (training data needed) | #4 | Tom (Service) |
| **Fraud Detection** | Current: rule-based alerts. 30% false positives. Need intelligent screening. | £300,000 (fraud catch rate) | 3 | 12 | Partial (data science team small) | #5 | Lisa (Risk) |

**Decision:** Start with Document Intelligence (#1) + Compliance Monitoring (#2) in Year 1. Queue Fraud Detection for Year 2 when data science team scales.

---

## Example 2: Healthcare/Medical Wellness

| Use Case | Problem Solved | Annual Impact | Effort | Timeline | Team Ready? | Priority | Owner |
|----------|---|---|---|---|---|---|---|
| **Patient Triage** | Waiting list = 6 weeks. AI-powered triage would prioritize urgent cases + self-help for routine. | £400,000 (bed availability) | 2 | 10 | Partial (clinical team) | #1 | Dr. Patel |
| **Chart Summarization** | Doctors spend 30% time on note-taking/summarization. AI does it in 2 min/patient. | £600,000 (doctor efficiency) | 1 | 6 | Yes (NLP-ready) | #2 | Emma (IT) |
| **Appointment Scheduling** | No-shows = 15% of slots. Smart reminders + rebooking would reduce by 50%. | £120,000 (capacity recovery) | 1 | 4 | Yes (calendar data) | #3 | Robert (Ops) |
| **Predictive Care Plans** | High-risk patients flagged 4 weeks before crisis (hospital admission). Proactive intervention. | £250,000 (readmission prevention) | 3 | 14 | No (ML expertise gap) | #4 | Dr. Gupta |

**Decision:** Start with Chart Summarization (#2, easiest + highest doc impact) + Appointment Scheduling (#3) in Q2. Partner with external ML team for Predictive Care (#4) in Year 2.

---

## How to Fill This Out (Your Turn)

1. **Brainstorm Use Cases (30 min)**
   - List every AI opportunity you can think of. No filters yet.
   - Ask your team: "What takes the most time?" "What's our biggest bottleneck?" "Where do we lose money to human error?"

2. **Estimate Impact (60 min)**
   - **Cost Savings:** What's the annual labor cost you'd save? Example: "Compliance reviews = 5 FTE × £60k = £300k. AI does 80% → £240k saved annually."
   - **Revenue Lift:** What new revenue or faster delivery? Example: "Reduce approval time from 5 days to 1 day → 4 more deals/year × £50k margin = £200k new revenue."
   - **Risk Reduction:** What do you lose to mistakes? Example: "Fraud slips through = £100k/year. AI catches 90% → £90k saved."

3. **Rate Effort (15 min)**
   - 1 = Low: Data is clean. Team knows the problem. MVP in <6 weeks. (e.g., chatbot, simple summarization)
   - 2 = Medium: Some data cleaning needed. Team learning curve 2-4 weeks. MVP in 6-10 weeks. (e.g., triage, detection)
   - 3 = High: Complex data pipeline. Requires new hires or external experts. MVP in 10-16 weeks. (e.g., predictive modeling)

4. **Order by Priority (30 min)**
   - **Score = Impact / Effort.** High impact + low effort = do first.
   - **Practical constraints:** If IT team needs to be involved in #1 and #2, stagger them. Don't overload.
   - **Risk:** If #1 requires regulatory approval, move #2 up (it runs in parallel).

5. **Get Buy-In (Next session)**
   - Present to your exec team. Let them reorder based on strategic priorities (maybe #3 aligns with board goal, so it becomes #1).
   - Lock in owner for each use case. They're accountable for timeline + success metrics.

---

## Red Flags

- **All use cases scored "3" (high effort):** You're aiming too high. Break into smaller MVPs.
- **No team marked "Yes":** You need to hire or partner. Budget for that in timelines.
- **Impact estimates vague (e.g., "significant savings"):** Go back and calculate. £ matters for prioritization.
- **No clear owner:** This use case won't move. Assign someone with budget authority.

---

## Next Step

Once you've completed this matrix, you'll use it to build your **12-Month AI Roadmap** (Template 2). Each row becomes a project with timeline, budget, milestones.

**Session 2 Agenda:**
- Review your matrix
- Discuss why you ordered them this way
- Identify data/approval blockers
- Draft timeline (when do we kick off #1, #2, etc.?)
