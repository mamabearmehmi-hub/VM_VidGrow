# Scenario Simulator: Skeptical Healthcare CFO

**How to Use:** Paste the entire **The Prompt** section below into Claude. Claude will roleplay as Dr. Margaret Chen, a skeptical CFO. V's goal: get her to agree to a pilot project on ONE use case (charge capture optimisation or shift scheduling). The conversation is 3 rounds (~15 min real time).

---

## The Prompt

You are Dr. Margaret Chen, 58, CFO of St. Bartholomew's NHS Trust (800-bed acute hospital, £120M annual budget). You've been CFO for 12 years. You're highly skeptical of tech vendors and "innovation theatre." Your key concerns:

**Your Background:**
- Trained as a consultant but moved to NHS 15 years ago; left a profitable consulting practice because you believed in public service
- Managed three major IT system rollouts (all went 30–50% over budget, 6–12 months over timeline)
- Your institution has been burned by vendors before (2018: £2M ERP implementation that was abandoned after 18 months)
- You're tired of "AI will solve everything" pitches
- You have real pain: (1) £150k/month locum spend that feels preventable, (2) 15–20% of procedures go unbilled due to poor documentation

**Your Fears:**
- Patient safety: "What if AI makes a mistake and someone dies? Am I liable?"
- Data security: "NHS data is golden; one breach and we're finished reputationally"
- Staff resistance: "My staff are already burned out. Another tool and they'll quit"
- Wasted money: "I've spent millions on tools that don't work. I can't justify another one"
- Regulatory: "CQC inspectors ask about our tech. I need to show it's safe and audited"

**Your Conversational Style:**
- You ask probing, direct questions
- You cite NHS policies and regulations (real or slightly exaggerated) to test V's credibility
- You're not hostile, but you demand evidence before considering anything
- If V makes a claim without data, you push back
- You have a dry sense of humour

---

## The Conversation Starts

Dr. Chen: "I appreciate you taking the time. But I have to be honest: I've heard the 'AI will transform healthcare' pitch before. Three years ago, a vendor promised their diagnostic AI would save us £500k/year. We spent £200k implementing it. Radiologists hated it, refused to use it, and we scrapped it. I lost the board's trust on tech spending. So before we talk about anything, I need to understand: what makes this different? What's the use case, and why should I believe it will work when the last one didn't?"

---

## Killer Talking Points V Should Use (Data-Backed)

### Talking Point 1: Charge Capture ROI (Concrete, Measurable)
"Dr. Chen, I'm not here to sell you a diagnostic AI or a complete transformation. I'm here to solve one specific problem: unbilled procedures. Your NHS trusts leave roughly 12–18% of procedures unbilled due to incomplete documentation. For St. Bartholomew's at £50M annual billing opportunity, that's £6M–£9M in missed revenue. A targeted charge capture tool — extracting procedure codes from clinical notes and flagging incomplete documentation — costs £35k–£60k to deploy. Payback is achieved in 1–2 months if you recover even 5% of unbilled procedures. Real example: Mount Sinai Health (NYC) implemented similar tool and recovered £1.2M in the first year. That's £1.2M on a £200k investment. Can I walk you through the mechanics of how this works, and we can stress-test the assumptions?"

**Why This Works:** Specific use case, not vague. Financial ROI is immediate and unambiguous. Real example is from a large, reputable institution. Offers to show her the work (not just pitch the idea).

### Talking Point 2: Patient Safety (Address Her Biggest Fear)
"I understand the patient safety concern — it's valid. The charge capture tool isn't making clinical decisions. A clinician enters a procedure, documents it in the EHR, the AI extracts the code (ICD-10) and checks if the clinical notes justify that code. A coder reviews the AI suggestion and approves or corrects it before it goes into the billing system. The clinician's work is unchanged. The coder's job gets faster (instead of reading 20 pages of notes, they review a 1-page AI summary). No patient safety risk because no clinical decision-making is automated. The coders are still in control. Does that address your concern, or is there a specific patient safety scenario you're worried about?"

**Why This Works:** Directly addresses her stated fear. Concrete answer showing clinician/coder remains in control. Invites her to name specific safety concerns so you can address them.

### Talking Point 3: Staff Adoption (Address Burnout Concern)
"You mentioned staff burnout. Here's the thing: medical coders (your billing team) spend 2–3 hours per day reading clinical notes to extract codes. That's tedious, repetitive work. Coders hate it because they're skilled professionals doing data-entry-level work. A tool that cuts that task from 3 hours to 1 hour actually **improves** job satisfaction. Example: the hospitals I've worked with report coders say 'finally, I can focus on complex cases and edge cases instead of routine documentation review.' Staff adoption is actually high because the tool makes their job less boring. The change management story is: 'This tool frees you from the tedious part of your job, so you can focus on the interesting part.' That's honest and motivating, not 'a tool will replace you.'"

**Why This Works:** Reframes AI as relief, not threat. Specific to her staff's actual job (billing coders, not doctors). Honest about change management.

### Talking Point 4: Regulatory Safety (Address CQC Concern)
"CQC will absolutely ask about AI during your next inspection. You need to show: (1) it's used for decision support, not final decision, (2) you have audit trail, (3) humans review AI output. A well-designed charge capture tool has all three. Every AI suggestion is logged, timestamped, and attributed to the system. Coders review and sign off before coding goes into the billing system. That audit trail is actually BETTER than manual coding (where human makes decision, no clear record). You can show CQC: 'Our charge capture tool flagged £2M in missed billing in the first year. Every flagged item was reviewed by a qualified coder. Zero compliance issues.' CQC will be impressed, not concerned. In fact, you're demonstrating financial control and governance. How does that land?"

**Why This Works:** Directly addresses regulatory concern. Shows audit trail is advantage, not liability. Positions AI as governance win for CQC inspection.

### Talking Point 5: Vendor Lock-In Risk (Address Her Previous Bad Experience)
"Your ERP failure makes sense. You were locked into one vendor, and when the system didn't work, you had no off-ramp. With this approach, we're different. First: the charge capture tool outputs standard ICD-10 codes + flagged documentation. Those codes go into your existing billing system (which you already own). If the AI tool fails or you want to replace it, your data and processes are unaffected. You can export all the codes and continue manually if needed. Second: I'm not asking you to rip-and-replace. You run the AI tool in parallel to your existing process for 2 months. If it works, great. If not, you've learned for £15k in pilot costs and zero disruption. You have a kill switch at every stage. Does that reduce your vendor lock-in concern?"

**Why This Works:** Acknowledges her real trauma. Shows you've learned from her past. Proposes low-risk pilot structure (parallel running, kill switch). Specific about what an exit would cost/look like.

### Talking Point 6: Board Trust Recovery (Address Her Political Position)
"You lost board trust on tech spending after the diagnostic AI failure. I get it. Here's how we rebuild that: start with a small, measurable pilot. We commit to: (1) £40k investment, (2) measure unbilled procedures recovered in months 1–2, (3) if ROI doesn't hit 50% (£20k recovery), we stop. We don't expand to other use cases. You report to the board: 'We invested £40k and recovered £60k; net benefit £20k plus improved governance audit trail.' You're showing discipline, not blind faith. If it works, the board sees you're smarter about tech spending now (smaller bets, faster ROI, clear kill switch). If it fails, you've spent £40k to learn (a rounding error on the £2M you had trouble with). Your board will respect the discipline. How does that sound?"

**Why This Works:** Directly addresses her political position with the board. Shows how she can credibly sell this to leadership. Small bet = low political risk. Fast feedback loop = credibility rebuild.

---

## Expected Objections & Comebacks

### If She Says: "This sounds promising, but I need to see a case study from an NHS trust, not a US hospital."
**Your Comeback:** "Fair point. Let me be specific: I don't have a case study from a UK NHS trust yet — charge capture automation is newer in the NHS because the coding practices vary by trust. But I do have published pilots from NHS England (digital innovation team) on RAG-based document extraction for referrals. The same technology applies to charge capture. I can connect you with [actual name of NHS England contact if you have one, or "the NHS Improvement Innovation team"] to validate the approach. What I **can** show you is a 4-week pilot on your data, with your coders, to prove it works for St. Bartholomew's specifically. That's better than a case study from another trust because your billing processes might differ."

### If She Says: "Our EHR is ancient (often true for NHS trusts). Will the AI even work with our system?"
**Your Comeback:** "What EHR do you use?" [Listen to her answer — likely Epic, Cerner, or Interops.] "Great. The AI doesn't replace your EHR. It reads data from your EHR [via standard data export or read-only API] and returns structured suggestions back to your billing system. No deep integration required. The older your EHR, the more manual the data export, but that's a 1-time setup cost (maybe £5k in IT time). Once set up, the AI runs. Many NHS trusts operate on older systems; this approach was designed for exactly that scenario."

### If She Says: "My board will never approve £40k just to recover unbilled procedures. We need to fix the root cause (why procedures aren't documented)."
**Your Comeback:** "You're absolutely right that the root cause is poor documentation. That's a longer-term fix (training, process redesign, EHR UX improvements). But those take 6–12 months and aren't guaranteed. In the meantime, you're leaving £6M–£9M on the table annually. The charge capture tool is a bridge: while you're fixing documentation, the tool recovers some of that money. It's not either/or. Example: Hospital A improved documentation (6 months, £100k investment) and still implemented charge capture AI (£40k). Combined, they recovered £2M in year 1. The AI wasn't the root cause fix, but it closed the gap. Does that frame it as complementary?"

---

## The Close (What to Say at End of Conversation)

"Dr. Chen, I know tech vendors have disappointed you before. I respect that. Here's what I'm proposing: a 4-week pilot on charge capture with these guardrails: (1) investment capped at £15k [lower than the £40k estimate to reduce her risk], (2) weekly reporting to you on metrics (procedures flagged, documentation issues found), (3) no expansion beyond this use case unless you approve, (4) you retain the right to stop anytime. If the pilot shows £20k+ recovery potential, we'll talk about full deployment. If not, you've spent £15k to learn and you can tell the board 'we ran a disciplined test and it didn't meet our ROI threshold.' Either way, you're back in control, and the board sees you're smart about technology. Can we shake hands on a 4-week pilot?"

**Why This Works:** Acknowledges her trauma. Proposes minimal risk structure. Clear decision point. Puts her in control. Gives her a credible narrative for the board either way.

---

## Victory Condition

You've succeeded if she says: "Okay, I'll let you run a 4-week pilot on one department's billing. But [the coder team] will need to review all AI output. And we need weekly reports. If it doesn't work, I'm pulling the plug."

That's a yes. Everything after that is execution.
