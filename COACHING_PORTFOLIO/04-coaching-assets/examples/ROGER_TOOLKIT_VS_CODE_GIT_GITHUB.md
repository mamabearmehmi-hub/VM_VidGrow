---
marp: true
theme: default
paginate: true
backgroundColor: #fafafa
color: #2d2d2d
style: |
  section { font-family: 'Inter', sans-serif; padding: 44px 56px; }
  h1 { color: #5b21b6; font-size: 2rem; border-bottom: 3px solid #e9d5ff; padding-bottom: 10px; }
  h2 { color: #7c3aed; font-size: 1.4rem; }
  h3 { color: #059669; font-size: 1rem; text-transform: uppercase; letter-spacing: 1px; }
  strong { color: #5b21b6; }
  em { color: #d97706; font-style: normal; font-weight: 700; }
  table { width: 100%; border-collapse: collapse; font-size: 0.82rem; }
  th { background: #5b21b6; color: white; padding: 10px; }
  td { padding: 9px 12px; border-bottom: 1px solid #e9d5ff; }
  blockquote { background: #fef3c7; border-left: 4px solid #d97706; padding: 14px 20px; border-radius: 0 8px 8px 0; }
  .callout { background: #ecfdf5; border: 2px solid #6ee7b7; border-radius: 10px; padding: 16px 20px; margin: 14px 0; }
  .analogy { background: #f0f4ff; border-left: 4px solid #6366f1; padding: 14px 20px; border-radius: 0 8px 8px 0; margin: 14px 0; font-style: italic; }
  footer { color: #a78bfa; font-size: 0.68rem; }
footer: "Roger's Toolkit — VS Code, Git & GitHub | V's Teaching Series | 2026"
---

# Your Toolkit: VS Code, Git & GitHub
## Plain English for Business Analysts — No Jargon Allowed

**By V** | Senior AI Consultant
*"You don't need to become a developer. You need to understand the tools developers use — so you can work alongside them, and build your own AI agent."*

---

# Why This Matters for You as a BA

Before we learn what these tools are, let's be clear about *why you care*.

| Without these tools | With these tools |
|---------------------|-----------------|
| Your agent files get lost or overwritten | Your files are backed up and versioned forever |
| You can't share your agent with a colleague | You copy the folder, they have it immediately |
| If something breaks, you can't undo it | You press "undo" on any change, any time |
| Your work lives only on your laptop | Your work lives in the cloud, on any device |

> **The real reason:** When you build your BA agent, these three tools are the difference between a folder of files that could get deleted and a *professional, versioned, shareable product*.

---

<!-- _backgroundColor: #5b21b6 -->
<!-- _color: #ffffff -->

# Tool 1 of 3
# VS Code
## *"Your agent's home"*

---

# VS Code — The Filing Cabinet with a Brain

<div class="analogy">
💡 <strong>The BA Analogy:</strong> Think of VS Code as the world's best filing cabinet. It opens every type of document — Word, spreadsheets, code, Markdown — in one place. But unlike your SharePoint folder, it also <em>understands</em> what's inside the files. It can spell-check your agent's instructions, show you the structure of a document, and even preview a slide deck while you're writing it.
</div>

**What it actually is:** A text editor made by Microsoft. Free. Used by millions of developers — and increasingly, by BAs building AI systems.

**Why you use it:**
- Opens your ba-agent/ folder and shows all 5 files side by side
- The MARP extension renders your slide deck in real time on the right
- The Claude extension lets you talk to your agent in the sidebar

---

# VS Code in Three Pictures

```
YOUR SCREEN IN VS CODE:

LEFT PANEL          │  CENTRE            │  RIGHT PANEL
(File Explorer)     │  (Edit your files) │  (Live Preview)
                    │                    │
📁 ba-agent/        │  # soul.md         │  [MARP SLIDE]
  📄 soul.md   ← click │  I am Roger...  │  ┌──────────┐
  📄 skill.md        │  ## My style      │  │ Your     │
  📄 memory.md       │  With executives: │  │ slide    │
  📄 manifest.json   │  ...              │  │ renders  │
  📁 templates/      │                   │  │ here     │
                    │                   │  └──────────┘
```

**That's it.** Left = your files. Centre = what you're editing. Right = what it looks like.

---

# Installing VS Code (10 minutes, once)

**Step 1:** Go to code.visualstudio.com → click Download for Mac

**Step 2:** Install these three extensions (click the blocks icon on the left panel):

| Extension | Search for | Why |
|-----------|-----------|-----|
| **Marp for VS Code** | "Marp" | Turns your .md files into slide decks |
| **Claude for VS Code** | "Claude" | Your AI agent lives in the sidebar |
| **Markdown All in One** | "Markdown All" | Makes writing .md files easier |

**Step 3:** Open your ba-agent folder:
- File → Open Folder → select `.claude/skills/ba-agent/`

<div class="callout">
✅ <strong>You're set up.</strong> VS Code remembers your folder. Every time you open it, your agent files are right there.
</div>

---

<!-- _backgroundColor: #5b21b6 -->
<!-- _color: #ffffff -->

# Tool 2 of 3
# Git
## *"The undo button for your entire project"*

---

# Git — The Track Changes That Never Forgets

<div class="analogy">
💡 <strong>The BA Analogy:</strong> You know how Word has "Track Changes"? Git is Track Changes for an entire project — every file, every edit, going back to the beginning of time. But instead of seeing red strikethrough text, you see a clean history: "Roger changed soul.md on 14 April — here's exactly what changed."
</div>

**The key difference from Track Changes:**
- Word Track Changes: only the last author knows what changed
- Git: *every change is permanently recorded with who, what, and why*

**What you do with it:**
```
You make changes to your agent files →
You "commit" those changes (like hitting Save + Add a note) →
Git records: what changed, when, and your note →
You can undo any commit, any time, going back years
```

---

# The Three Git Commands Roger Needs

That's right — you only need three. Everything else is for developers.

```bash
# 1. See what changed (run this first, always)
git status

# 2. Stage the changes (tell Git "I want to save this")
git add soul.md

# 3. Save the changes with a note (the "Track Changes" note)
git commit -m "Updated my communication style for executives"
```

<div class="callout">
✅ <strong>That's it.</strong> Status → Add → Commit. Status → Add → Commit. Every time you update your agent.
</div>

<div class="analogy">
💡 <strong>The BA Analogy:</strong> Think of a "commit" like a version of a document. "v1.0 – first draft", "v2.0 – after stakeholder review", "v3.0 – final approved". Git does this automatically, with precise detail about what changed.
</div>

---

# Why Git Matters for Your BA Agent

Here's the real reason Git matters for you:

**Without Git:**
> Roger updates `soul.md` → something breaks → Roger has no idea what changed → starts again from scratch.

**With Git:**
```
git log                    ← shows every change ever made
git diff HEAD~1 soul.md    ← shows exactly what changed since last save
git revert [commit-id]     ← goes back to the working version in 10 seconds
```

<div class="callout">
✅ <strong>The professional BA promise:</strong> You never lose work. Every change is traceable. Every version is recoverable. When your manager asks "why did the agent start doing X differently?" — you can show them exactly which file changed, when, and what was in it before.
</div>

---

# Git vs SharePoint — What's the Difference?

| Feature | SharePoint | Git |
|---------|-----------|-----|
| Version history | ✅ Yes (coarse) | ✅ Yes (precise, line-by-line) |
| Who changed what | ✅ Username only | ✅ Username + exact changes |
| Undo a specific change | ❌ Restore whole file only | ✅ Undo one change, keep the rest |
| Works offline | ❌ Needs internet | ✅ Fully offline |
| Free | ✅ (via licence) | ✅ Always free |
| Used in regulated enterprises | ✅ For docs | ✅ For code and agent files |

**Roger's enterprise setup:** Your agent files live in SharePoint (for Copilot). But when you're developing locally in VS Code, Git tracks every change. Best of both worlds.

---

<!-- _backgroundColor: #5b21b6 -->
<!-- _color: #ffffff -->

# Tool 3 of 3
# GitHub
## *"The cloud backup — and your professional portfolio"*

---

# GitHub — The Company Intranet for Code

<div class="analogy">
💡 <strong>The BA Analogy:</strong> GitHub is like a company intranet — but instead of policy documents and HR forms, it stores projects (called "repositories" or "repos"). Every project has its own folder. You can make it private (just you) or public (anyone in the world can see it). It keeps a backup of every version ever committed via Git.
</div>

**Three things GitHub does for you:**

1. **Backup** — if your laptop dies, your agent files are safe in GitHub
2. **Share** — send someone a link, they have everything immediately
3. **Portfolio** — your GitHub profile shows every project you've built

<div class="callout">
💡 <strong>Why V has two GitHub profiles:</strong> <em>mamabearmehmi-hub</em> = professional work she shows clients. <em>vm799</em> = personal experiments and earlier builds. Think of it as: client portfolio vs. private sketchbook.
</div>

---

# GitHub in Plain English — The Key Terms

| Term | The BA Translation |
|------|-------------------|
| **Repository (repo)** | A project folder in GitHub — like a SharePoint Document Library for one project |
| **Push** | Upload your latest commits to GitHub (like syncing to OneDrive) |
| **Pull** | Download the latest version from GitHub (like refreshing a shared doc) |
| **Clone** | Download a copy of a project to your laptop for the first time |
| **Branch** | A parallel version of the project (like "Draft" vs "Final" in the same folder) |
| **Commit** | A saved version with a note (see Git section) |
| **README** | The front page of a project — what it does, how to use it |

**Roger's likely use:** You will rarely need to push or pull. Your agent files are local (VS Code) and synced to SharePoint (for Copilot). GitHub is for if you ever want to share your agent as a public template.

---

# How the Three Tools Work Together

```
YOUR LAPTOP                    THE CLOUD
                               
┌─────────────────────┐        ┌──────────────────────┐
│   VS CODE           │        │   GITHUB              │
│   (where you work)  │──push──▶  (where it's backed   │
│                     │◀─pull──   up + shared)          │
│  📁 ba-agent/       │        │                       │
│    soul.md          │        │  github.com/you/       │
│    skill.md         │        │    ba-agent/           │
│    memory.md        │        │      soul.md           │
│                     │        │      skill.md          │
│  [GIT tracks        │        │      memory.md         │
│   every change]     │        │                       │
└─────────────────────┘        └──────────────────────┘
         │
         ▼
┌─────────────────────┐
│   SHAREPOINT        │
│   (for Copilot      │
│    at your firm)    │
│                     │
│  BA Agent Workspace/│
│    soul.md (copy)   │
│    skill.md (copy)  │
└─────────────────────┘
```

---

# Roger's Daily Workflow (Simplified)

**When you update your agent:**

```
1. Open VS Code → open ba-agent/ folder

2. Edit soul.md (or whichever file needs updating)
   → MARP preview updates on the right as you type

3. Save the file (Cmd+S)

4. Open terminal in VS Code (Ctrl+` )
   Type: git status        ← see what changed
   Type: git add soul.md   ← stage the change
   Type: git commit -m "Updated exec comms style based on CFO feedback"
   
5. Optional: upload to GitHub
   Type: git push           ← backs it up to cloud

6. Copy updated file to SharePoint
   → Copilot Studio picks up the new version automatically
```

**Total time: 2 minutes.** Less time than sending an email.

---

# The Clever Analogies — Quick Reference

<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px">
<div class="callout">

### VS Code
Like your desk at work — everything you need in one place, organised exactly how you want it.

*"My desk, but for agent files"*

</div>
<div class="callout">

### Git
Like Track Changes in Word, but for every file in your project, with perfect memory going back to day one.

*"The undo button that never forgets"*

</div>
<div class="callout">

### GitHub
Like SharePoint for project folders — but public, global, and free. Your professional CV for technical work.

*"SharePoint meets LinkedIn portfolio"*

</div>
</div>

---

# What Roger Does NOT Need to Know

To reassure you — here's what developers do with these tools that you don't need to touch:

| Developer thing | Roger's reality |
|----------------|----------------|
| Branches and merging | You work on one version. No branches needed. |
| Pull requests and code reviews | Your agent files don't need code review. |
| CI/CD pipelines | Not relevant to your .md files. |
| Command line gymnastics | You need 3 commands. That's it. |
| Package managers (npm, pip) | Only if you run Python agents — V handles this. |

> **The 80/20 rule:** Three commands (`git status`, `git add`, `git commit`) cover 90% of what a BA building their first AI agent ever needs. Everything else is a nice-to-have.

---

# Your First 10 Minutes in VS Code (Do This Now)

**1. Open VS Code** (should be installed from ICM module)

**2. Open your agent folder:**
File → Open Folder → navigate to `.claude/skills/ba-agent/`

**3. Open soul.md** (click it in the left panel)

**4. Enable MARP preview:**
Press `Cmd+Shift+P` → type "Marp: Open Preview" → Enter
*Your file appears on the left, slides on the right*

**5. Make a tiny edit** — add one word anywhere in soul.md

**6. Open the terminal:**
View → Terminal (or Ctrl+`)

**7. Type these three commands:**
```bash
git status            # see your change highlighted
git add soul.md       # stage it
git commit -m "First commit — testing Git"  # save it
```

**You just used Git.** That's the whole workflow.

---

<!-- _class: lead -->
<!-- _backgroundColor: #5b21b6 -->
<!-- _color: #ffffff -->

# You now know VS Code, Git, and GitHub.

**VS Code** = where you work
**Git** = the undo button that never forgets
**GitHub** = the cloud backup + portfolio

*"You don't need to code. You need to understand the tools — so your agent files are safe, versioned, and shareable. Now they are."*

---

*V* — Senior AI Consultant
*7+ years in Financial Services AI | Nearly £1 trillion AUM managed*

Next: **Building Your First Agent in VS Code** →
Type: `BA Builder: interview me`
