# Client Onboarding — Retail Invoice Automation

**Duration:** 1 week (3 sessions)  
**Prerequisite:** Signed statement of work  
**Deliverable:** Live system processing real invoices

---

## Session 1: Discovery & Data Gathering (Day 1, 60 min)

### Before Session
Client prepares:
- [ ] List of all suppliers/distributors (name, contact, what they supply)
- [ ] 5 sample invoices (PDFs or photos — different suppliers)
- [ ] List of products they purchase regularly (top 20 items minimum)
- [ ] Google account email (for Drive/Sheets access)

### During Session
V does:
- [ ] Walk through system demo (10 min — show sample run)
- [ ] Collect supplier list → populate `ref/vendor_catalog.json`
- [ ] Collect product list → populate `ref/master_items.json`
- [ ] Review sample invoices → identify extraction challenges
- [ ] Set thresholds (price tolerance, anomaly detection) → update `config/retail-rules.yaml`
- [ ] Create Google Drive folder structure with client
- [ ] Share service account with client's Drive

### After Session
V does:
- [ ] Populate all reference files
- [ ] Run 5 sample invoices through system
- [ ] Note any extraction issues → adjust fuzzy matching
- [ ] Send client accuracy report

---

## Session 2: Testing & Validation (Day 3, 45 min)

### Before Session
V prepares:
- [ ] System configured with client's data
- [ ] 5 sample invoices processed
- [ ] Accuracy report ready

### During Session
- [ ] Review extraction results together
- [ ] Client validates: "Is this right? Is that item name correct?"
- [ ] Adjust fuzzy matching thresholds if needed
- [ ] Test Google Sheets output (live append)
- [ ] Walk through audit trail (runs/ folder)
- [ ] Address questions

### After Session
V does:
- [ ] Apply any corrections from client review
- [ ] Process 5 more invoices (different suppliers)
- [ ] Achieve 95%+ accuracy before Session 3

---

## Session 3: Go-Live & Training (Day 5, 60 min)

### Before Session
V prepares:
- [ ] System achieving 95%+ accuracy
- [ ] Google Drive monitoring active
- [ ] Google Sheets populated with test data
- [ ] Weekly email template configured

### During Session
- [ ] Client uploads real invoice → watch system process live
- [ ] Walk through Google Sheet (explain columns, how to filter)
- [ ] Show how to add new products (`ref/master_items.json`)
- [ ] Show how to add new suppliers (`ref/vendor_catalog.json`)
- [ ] Explain weekly email (what to look for)
- [ ] Explain anomaly alerts (what they mean)
- [ ] Hand over SUPPORT_CONTACT.txt
- [ ] Record Loom video of this session (client training reference)

### After Session
V does:
- [ ] Confirm system running autonomously
- [ ] Send handover package (README, CLAUDE.md, SUPPORT_CONTACT.txt)
- [ ] Schedule first monthly check-in (30 days out)
- [ ] Move to maintenance retainer

---

## Handover Package (What Client Receives)

| File | Purpose | Client Can Edit? |
|---|---|---|
| README.md | How to use system | Read only |
| CLAUDE.md | Agent identity + constraints | Read only |
| SETUP_GUIDE.md | Google integration steps | Read only |
| SUPPORT_CONTACT.txt | Escalation path + SLA | Read only |
| config/retail-rules.yaml | Thresholds + settings | Yes (with guidance) |
| ref/master_items.json | Product catalog | Yes |
| ref/vendor_catalog.json | Supplier directory | Yes |
| demo/ | Offline testing | Yes |
| Loom video | Training walkthrough | Watch anytime |

---

## Post-Onboarding Checkpoints

| When | What | Duration |
|---|---|---|
| **Week 2** | Quick check: any issues? Accuracy OK? | 15 min call |
| **Month 1** | First monthly review. Adjust thresholds. Review anomalies. | 30 min call |
| **Month 3** | Quarterly review. Update master list. Discuss upsells. | 45 min call |
| **Month 6** | Mid-year review. System health. New features? | 30 min call |
| **Month 12** | Annual review. Renew retainer. Plan Year 2. | 45 min call |

---

## Common Client Questions (FAQ)

**Q: What if a new supplier starts sending invoices in a different format?**  
A: Add supplier to vendor_catalog.json. If format is very different, V may need to adjust extraction (covered under retainer).

**Q: Can I add products myself?**  
A: Yes. Edit ref/master_items.json. Follow existing format. Changes apply next run.

**Q: What happens if extraction gets something wrong?**  
A: System flags low-confidence items for review. You correct it, system learns. Accuracy improves over time.

**Q: Can I get a dashboard?**  
A: Basic data is in Google Sheets (filter/sort/chart yourself). Full dashboard is an upsell (£2,000).

**Q: What if I want to add another location?**  
A: Each location needs its own Google Drive folder + Sheets. Multi-location rollout is an upsell (£5,000+).

---

## Onboarding Checklist (V's Internal Use)

- [ ] SOW signed
- [ ] Session 1 scheduled
- [ ] Client sent prep list
- [ ] Reference data collected
- [ ] System configured
- [ ] 5 sample invoices processed
- [ ] Accuracy >95%
- [ ] Session 2 completed (client validation)
- [ ] 10+ invoices processed total
- [ ] Accuracy >98%
- [ ] Session 3 completed (go-live)
- [ ] Handover package sent
- [ ] Loom video recorded
- [ ] Monthly check-in scheduled
- [ ] Retainer invoice sent

---

*Process Pro AI & Automation Solutions*  
*vaishalimehmi@yahoo.co.uk*
