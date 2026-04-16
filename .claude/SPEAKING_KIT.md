# Speaking Kit — From Script to Content (LinkedIn, Teaching, Sales)

**Companion to:** DAILY_SPEAKING_SCRIPT.md  
**Updated:** 2026-04-16  
**Use case:** Record, post, teach, repurpose the speaking material into revenue

---

## Recording Checklist (10-min Loom Video)

**Setup (2 min before you hit record):**
- [ ] Quiet space (close Slack, email, calendar)
- [ ] Good lighting (face lit, no backlit)
- [ ] Microphone working (plug in USB or test laptop mic)
- [ ] Open DAILY_SPEAKING_SCRIPT.md on second monitor or printed
- [ ] Loom open, ready to record
- [ ] Set phone to silent

**Recording:**
- [ ] Click "Record" in Loom
- [ ] Read hook slowly (0:00–0:30)
- [ ] Pause 2 seconds after hook (let it land)
- [ ] Continue with context (1m, slow)
- [ ] Pause before first primitive (Scheduled Tasks)
- [ ] Read each primitive fully (use real examples, pause between)
- [ ] Integration section (explain how they fit)
- [ ] Strong close (45 sec, confident)
- [ ] Natural ending (no "thanks for watching")

**Recording tips:**
- Don't script-read. Use the script as anchor points, speak naturally.
- Pause for 2 seconds between major sections (editing trick: makes video feel paced, less like robot)
- If you mess up: stop, take a breath, re-read the sentence. Loom lets you trim.
- Your tone should be: "I know something you don't, and you need to hear this."

**Post-recording (Loom editor):**
- [ ] Trim silence at start/end (Loom: Timeline → trim)
- [ ] Add title: "What's Really Happening Inside Anthropic's Dispatch, Computer Use, and Scheduled Tasks"
- [ ] Add intro text: "The three primitives that enable always-on agents. Watch this if you're building AI products in 2026."
- [ ] Set privacy: Public (so you can share on LinkedIn)
- [ ] Copy share link

**Expected length:** 10:00–10:45 (under 11 min = LinkedIn will preview, viewers more likely to click)

---

## LinkedIn Post Template (Post Within 2 Hours of Recording)

### Version A: Thought Leadership / Teaching
```
The biggest misunderstanding about AI agents is that they can run without you.

They can't. Not yet.

Last week, Anthropic shipped three things that changed that. I spent 10 minutes breaking down what they actually mean and why your competitors will understand them before you do.

Watch: [LOOM LINK]

The three primitives:
1. Scheduled Tasks (agents that wake up on their own)
2. Computer Use (agents that use ANY software, no APIs needed)
3. Dispatch (agents that coordinate, not just react)

This is what separates founders who ship 3 months faster from those who build for 2 years.

#AIagents #Dispatch #ComputerUse #Anthropic #Founders
```

### Version B: Sales / Demo Lead Gen
```
You're still doing manual data entry. Your competitors are automating it.

The gap between you: three things Anthropic just shipped.

I recorded a 10-minute breakdown of how Computer Use + Scheduled Tasks + Dispatch work together. Watch, then book a 15-min call if it applies to you.

[LOOM LINK]

What you'll see:
- Why Computer Use changes the game (no API integration needed)
- How Scheduled Tasks = agents that don't sleep
- Why Dispatch is the missing piece (orchestration at scale)

If you're managing operations, finance close, underwriting, or compliance — this is relevant to you.

Book a call: [YOUR CALENDLY OR "DM ME"]

#AIagents #Automation #Dispatch
```

### Version C: Internal / Team Teaching
```
Building AI agents is harder than it looks because most frameworks miss something obvious:

Agents don't persist. They don't access legacy apps. They don't coordinate.

Anthropic just fixed all three.

I recorded a breakdown of the three primitives (Scheduled Tasks, Computer Use, Dispatch) and how they work together. Internal team only — watch before our Thursday sync.

[LOOM LINK]

This changes how we think about our own product roadmap.

cc @[team members]
```

**Posting instructions:**
1. Copy the template that fits your goal (A = teach, B = sell, C = internal)
2. Paste into LinkedIn post composer
3. Replace [LOOM LINK] with actual link from Loom
4. Optional: record a 15-second video teaser (you talking directly to camera, saying "watch the full 10-min breakdown" + link in comments)
5. Post immediately (morning 9–10 AM or 12–1 PM peak engagement)
6. Pin to your profile for 3 days
7. In comments: post the cold email (below) so people can reach out

---

## Cold Email Template (Send Within 24 Hours of Post)

**Use this in two ways:**
1. Post as a comment on your LinkedIn video (drives conversations onto your profile)
2. Send as actual email to warm leads (fund managers, compliance officers, CTO prospects)

```
Subject: Dispatch + Computer Use = your 3-month advantage

Hi [Name],

I just posted a 10-min breakdown of three Anthropic technologies that change what's possible with agents.

Most teams don't realize Computer Use solves their API integration nightmare. Dispatch solves their workflow coordination nightmare.

Are you managing:
- Month-end close or financial reporting?
- Compliance reviews or contract analysis?
- Underwriting or claims processing?

If yes, this applies to you. Specific example: one compliance team went from 40 manual hours to 4 (Computer Use handles legacy systems, no APIs needed).

Watch the video: [LOOM LINK]

If it resonates, let's talk for 15 minutes.

[Your name]
P.S. — The "three primitives" framework came from studying how Anthropic built these, not from marketing. Worth your time.
```

**Who to send this to (from your leads list):**
- Warm leads (already engaged: fund managers, fintech CTO, med tech)
- Recent Upwork message threads (acknowledge you saw their project, show this is relevant)
- Cold list from LinkedIn scraper (finance, ops, healthcare compliance)

**Expected reply rate:** 3–5% if targeted, 8–10% if warm leads.

---

## LinkedIn DM Follow-Up (If No Reply to Email)

**Send 3 days after post, if cold email got no reply:**

```
Hey [Name],

Saw you're working on [their recent job post / company update]. 

Dropped a 10-min video last week on Dispatch + Computer Use (Anthropic's new orchestration stack). Seems directly relevant to what you're building.

If you've got 10 min, watch: [LOOM LINK]

Genuinely curious if this unlocks anything for you.

—V
```

---

## How to Store + Reuse This (Sakura Integration)

**Add to Sakura Telegram commands:**

```
/speaking            → Links to current week's DAILY_SPEAKING_SCRIPT.md
/speak-record        → Shows recording checklist (copy-paste friendly)
/speak-post          → Shows 3 LinkedIn post templates
/speak-email         → Shows cold email template
/speak-refresh       → Reminds you to update script weekly (Sunday 8 PM)
```

**In SAKURA_HQ.html, add new section:**
```html
<li data-tab="speaking">🎤 Speaking Kit</li>

<!-- Speaking content -->
<div id="speaking-tab" class="tab-content">
  <div class="section-header">📺 This Week's Script</div>
  <p>Record a 10-min video using:</p>
  <pre>[PASTE HOOK, CONTEXT, PRIMITIVES]</pre>
  <button onclick="copyToClipboard('speaking-script')">Copy Script</button>
  <button onclick="window.open('file:///Users/mcmehmios/mcmehmios/.claude/DAILY_SPEAKING_SCRIPT.md')">Open Full Script</button>
  
  <div class="section-header">📝 LinkedIn Templates</div>
  <select id="post-template">
    <option value="teach">Version A: Thought Leadership</option>
    <option value="sell">Version B: Lead Gen</option>
    <option value="internal">Version C: Internal Teaching</option>
  </select>
  <button onclick="copyToClipboard(document.getElementById('post-template').value)">Copy Template</button>
  
  <div class="section-header">✉️ Cold Email</div>
  <button onclick="copyToClipboard('cold-email-speaking')">Copy Email Template</button>
</div>
```

---

## Weekly Cadence (Add to Sakura's Scheduled Reminders)

**Sunday 8 PM (Weekly refresh):**
```
Sakura: "Your speaking script refreshes tomorrow (Monday). 

New content from:
- JE VanClief: [latest video if available]
- Jeff Su: [latest video if available]
- Sabrina Romanov: [latest video if available]
- Nate B Jones: [latest video if available]

Did any of this change? Update DAILY_SPEAKING_SCRIPT.md by Monday morning so your video is current."
```

**Monday 9 AM (Post reminder):**
```
Sakura: "Recording time? 

Script is ready. Your 10-min video should be recorded + posted by 10 AM.

Have you recorded? (yes/no)
```

**Wednesday (Engagement check):**
```
Sakura: "How did the speaking video perform?

[Embed LinkedIn stats if possible]
- Views?
- Engagement?
- Any inbound interest?

If <20 views: repost to Stories + tag allies."
```

---

## Revenue Tracking (Connect to Your Three Funnels)

**Every speaking video should drive:**
1. **Upwork pipeline**: Post video in relevant proposal (Bid on AI/automation jobs, link your credibility)
2. **Cold email pipeline**: Send cold emails 24h after post (track opens + reply rate)
3. **Teaching pipeline**: Use script in actual coaching calls (clients see you're current on AI)

**Metrics to track (in LEADS_TRACKER):**
```
Date    | Video Title        | Views | DMs | Emails Sent | Replies | Pipeline $ 
2026-04-18 | Three Primitives | 47    | 3   | 12          | 1      | £2500
```

---

## FAQ: Staying Current Without Burnout

**Q: "How do I stay current on AI when it moves daily?"**  
A: You don't memorize everything. You watch ONE video per week from the 4 thought leaders. If it changes your mental model → update script → record. If not → reuse.

**Q: "What if I miss a refresh?"**  
A: Record the same script twice. Honest opening: "I released this last week, still valid. Here's why..." Viewers actually respect consistency over novelty.

**Q: "This feels like a lot of content creation."**  
A: It's 10 min recording + 15 min posting + 30 min outreach = 55 min per week. That's one Upwork proposal. You'll make £500+ from a single video converting to a cold lead. ROI is obvious.

**Q: "Can I batch these?"**  
A: Yes. Record 4 scripts on Sunday (40 min). Post them Monday–Thursday (4x the reach). Outreach happens Friday (max 2 hours).

---

## Asset Inventory (What You Now Have)

After 4 weeks of weekly videos:
- [ ] 4 speaking videos (portfolio evidence)
- [ ] 12 cold emails sent (tracked, optimized)
- [ ] 2–3 warm leads from video (documented in LEADS_TRACKER)
- [ ] LinkedIn algorithm boost (consistent posting = higher reach)
- [ ] Teaching material (reuse in coaching calls)
- [ ] Product validation ("People care about Dispatch" = evidence for your next agent)

**Revenue projection:**
- 8% of video viewers (if 50 views = 4 people)
- 3 cold emails from video per week = 1–2 replies per week
- 1 reply every 10 cold emails = 10% reply rate
- Repeat: £500 average deal
- **Per video: £250–500 pipeline value**

---

## Next Steps (Right Now)

1. [ ] Save DAILY_SPEAKING_SCRIPT.md (done)
2. [ ] Read it out loud once (feel the pacing)
3. [ ] Open Loom, hit record (10 min, today if possible)
4. [ ] Paste URL in LinkedIn template, post
5. [ ] Send cold emails to 3 warm leads + 5 cold prospects
6. [ ] Log results in LEADS_TRACKER (views, DMs, emails sent)
7. [ ] Set calendar reminder: Sunday 8 PM, "refresh speaking script"

**Estimated time: 90 min today (record + post + emails)**

---

*Template maintained by: V*  
*Partner file: DAILY_SPEAKING_SCRIPT.md (refresh weekly)*  
*Related tracking: LEADS_TRACKER (log all outreach from videos)*
