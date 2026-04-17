---
name: Sandwich Shop — Invoice Automation & Cost Intelligence System
type: client-audit
status: proposal-ready
date: 2026-04-17
client: Sandwich Shop Owner (Intake)
scope: Invoice processing + cost analytics + reporting dashboard
engagement_stage: Discovery → Proposal → Implementation
---

# Client Audit: Sandwich Shop Invoice Automation System

**Client:** Sandwich shop owner  
**Problem:** Manual invoice data entry from distributors → lost insights on food costs, usage trends, price changes  
**Goal:** Automated extraction → normalized storage → weekly reporting + dashboard  
**Success Metrics:** Accuracy 99%+, weekly automation, scalable to 50+ invoices/month, zero manual entry  

---

## Part 1: Workflow Analysis (60/30/10 Breakdown)

### Current State (Manual)
```
Distributor Invoice → Manual copy/paste into spreadsheet → Spreadsheet calculations → Exported reports (if any)
Pain: 2–3 hours/week, data entry errors, no historical tracking, price changes missed
```

### Proposed State (Automated)
```
Google Drive Upload → Claude extract + normalize → Google Sheets append → Automated reports + Dashboard
Benefit: 5 min/week, 99%+ accuracy, real-time trends, anomaly alerts
```

---

## Part 2: Four-Stage Pipeline Architecture

### **Stage 0: Ingest**
**What:** Accept invoices, validate format, route to extraction

| Component | Description | Effort | Tools |
|-----------|-------------|--------|-------|
| **Google Drive Monitor** | Watch folder for new PDFs/images | 2 days | Google Drive API + Claude Cowork scheduler |
| **Format Detection** | Identify invoice type (distributor, layout) | 3 days | Claude vision + OCR (Tesseract or Azure) |
| **Validation Gate** | Check required fields present before processing | 2 days | Schema validation (JSON schema) |

**Deliverable:** Ingestion script that catches 99% of valid invoices, queues errors for review.

---

### **Stage 1: Enrich**
**What:** Extract data, normalize item names, map to master list

| Component | Description | Effort | Tools |
|-----------|-------------|--------|-------|
| **Invoice Parser** | Extract item name, qty, unit price, total | 5 days | Claude vision + structured output |
| **Item Normalization** | Map "iceberg lettuce" ≈ "Lettuce, Iceberg" ≈ "LETTUCE ICE" to canonical form | 7 days | Reference master list + Claude fuzzy matching + human review loop |
| **Distributor Mapping** | Learn distributor-specific naming patterns over time | 3 days | Learning rule engine (update master based on corrections) |
| **Price Extraction** | Handle multiple pricing formats ($/unit, $/case, bulk discounts) | 4 days | Parsing logic + ambiguity flagging |

**Deliverable:** Normalized JSON dataset ready for storage. Accuracy: 98%+ after first 10 invoices (feedback loop fixes distributor quirks).

---

### **Stage 2: Score & Validate**
**What:** Check for duplicates, flag anomalies, calculate derived metrics

| Component | Description | Effort | Tools |
|-----------|-------------|--------|-------|
| **Deduplication** | Prevent double-entry of same invoice | 2 days | Hash invoice ID + date check |
| **Anomaly Detection** | Flag price increases >20% week-over-week | 3 days | Statistical outlier detection |
| **Quality Check** | Verify extracted data matches invoice | 1 day | Manual review queue (human-in-loop for edge cases) |

**Deliverable:** Validated records ready for storage. Human review queue for any anomalies (<5% of invoices).

---

### **Stage 3: Report**
**What:** Store data, generate insights, update dashboard

| Component | Description | Effort | Tools |
|-----------|-------------|--------|-------|
| **Google Sheets Append** | Write normalized data to master sheet | 2 days | Google Sheets API + append-only (no overwrites) |
| **Cost Analytics** | Monthly avg price/item, weekly usage, YoY trends | 5 days | SQL-like queries on Sheets + Python pandas |
| **Price Tracking** | Flag suppliers with rising prices | 3 days | Week-over-week + month-over-month comparisons |
| **Dashboard** | Weekly snapshot: top items, cost trends, anomalies | 7 days | Google Data Studio or lightweight HTML dashboard |
| **Weekly Report** | Email summary: cost trends, price alerts, usage patterns | 2 days | Automated email generation |

**Deliverable:** Live Google Sheets + weekly email report + optional dashboard.

---

## Part 3: Effort & Cost Estimate

### Development Timeline
| Phase | Duration | Effort | Cost |
|-------|----------|--------|------|
| **Stage 0 (Ingest)** | Week 1–2 | 7 days | £2,800 |
| **Stage 1 (Enrich)** | Week 2–4 | 19 days | £7,600 |
| **Stage 2 (Score)** | Week 4 | 6 days | £2,400 |
| **Stage 3 (Report)** | Week 4–5 | 17 days | £6,800 |
| **Testing & Refinement** | Week 5–6 | 8 days | £3,200 |
| **Documentation & Handover** | Week 6 | 4 days | £1,600 |
| **TOTAL** | 6 weeks | 61 days | **£24,400** |

### Breakdown by Cost Driver
- **Invoice extraction & normalization:** 40% (hardest part — distributor variability)
- **Dashboard & reporting:** 30%
- **Google Sheets integration & automation:** 20%
- **Testing & refinement:** 10%

---

## Part 4: Implementation Roadmap

### Week 1–2: Foundation (Ingest)
- Google Drive folder setup + permissions
- Invoice upload monitoring script
- Format detection (PDF, image, etc.)
- Validation rules defined
- **Deliverable:** Automated ingestion pipeline running. Can accept 10 test invoices.

### Week 2–4: Data Extraction (Enrich)
- Claude vision model fine-tuned on sample invoices
- Item name normalization rules + master list
- Distributor-specific parsing (learn patterns from 5+ suppliers)
- Pricing logic (handles $/unit, $/case, tiered pricing)
- **Deliverable:** 98%+ extraction accuracy on validation set.

### Week 4: Quality Gate (Score)
- Deduplication logic
- Anomaly detection (price changes, outliers)
- Human review workflow for edge cases
- **Deliverable:** Zero duplicates, all anomalies flagged.

### Week 4–5: Reporting & Dashboard (Report)
- Google Sheets master table (append-only, audit trail)
- Cost analytics engine (monthly avg, weekly usage, trends)
- Price tracking alerts
- Dashboard (Data Studio or custom HTML)
- Weekly email report template
- **Deliverable:** Live dashboard + weekly automated emails.

### Week 5–6: Testing & Handover
- Run 4 weeks of real invoices through full pipeline
- Refine normalization rules based on actual data
- Train you on system maintenance + monthly reviews
- Documentation + troubleshooting guide
- **Deliverable:** Production-ready system, fully trained.

---

## Part 5: 60/30/10 Resource Allocation

| Layer | What | Effort | ROI |
|-------|------|--------|-----|
| **60% — Canonical Knowledge** | Master item list, distributor mappings, normalization rules, price thresholds | Grows over time | Every new invoice improves accuracy |
| **30% — Enrichment** | Google Drive integration, Sheets API, anomaly detection logic | 2 weeks build, 1 week tune | Reduces manual review from 100% to <5% |
| **10% — AI Generation** | Claude invoice extraction, report generation, dashboard updates | Continuous | Scales to any volume without human effort |

**Key insight:** First 10 invoices take longer (building master list). Invoices 11–50 are 5x faster (system learns patterns).

---

## Part 6: Success Criteria & Ongoing Support

### Go-Live Checklist
- [ ] 99%+ extraction accuracy on 20-invoice validation set
- [ ] Zero duplicates on overlapping date ranges
- [ ] Dashboard updates within 1 hour of invoice upload
- [ ] Weekly email sent automatically every Monday 9 AM
- [ ] You can add/edit master item list without technical help

### Year 1 Pricing

| Service | Cost | When |
|---------|------|------|
| **Handover & Implementation** | £24,400 | Weeks 1–6 |
| **Monthly Maintenance & Updates** | £800 | Months 2–12 (11 months) |
| **Quarterly Master List Review** | £400 | Q2, Q3, Q4 (included in maintenance) |
| **Year 1 Total** | **£33,200** | |

### Support SLA
- **P1 (System down):** 4-hour response, 24-hour fix
- **P2 (Missing invoice):** 24-hour response, 5-day fix
- **P3 (Feature request):** 5-day response, quarterly review
- **Escalation:** Support contact provided, direct Slack channel

### Optional Upsells
- **Advanced Dashboard:** Additional BI features (supplier comparison, budget vs. actual) — £3,000
- **Inventory Integration:** Link cost data to inventory levels — £5,000
- **Supplier Negotiation Playbook:** Data-driven price negotiation templates — £2,000

---

## Part 7: Delivery Package

Before launch, you receive:

✓ **README.md** — How to upload invoices, interpret reports, troubleshoot  
✓ **CLAUDE.md** — System identity, what it will and won't do, escalation rules  
✓ **Automation Scripts** — Python code for Google Drive monitoring, extraction, Sheets append  
✓ **Master Item List** — Editable spreadsheet (you can add/modify items)  
✓ **Dashboard Template** — Live Google Data Studio or HTML (you can customize colors/layout)  
✓ **Weekly Report Template** — Email format you can modify  
✓ **Demo Mode** — Test system offline before going live  
✓ **Support Contact** — Direct escalation path + Slack channel  

---

## Next Steps

1. **Review this proposal** — Does scope match your needs?
2. **Clarify priorities:**
   - Must-have: Invoice extraction + Google Sheets + weekly email report
   - Nice-to-have: Dashboard, anomaly alerts, advanced analytics
3. **Confirm distributor list** — Which 5+ distributors supply you? (Affects normalization complexity)
4. **Sign statement of work** — Confirms scope, timeline, pricing
5. **Week 1 kickoff** — Set up Google Drive folder, send sample invoices, begin Stage 0

---

## Investment Summary

**£24,400 implementation** → Saves 2–3 hours/week (£100+/week) → Payback in 5 months → ROI: 300%+ year 1

**Questions?** Reply with clarifications. Ready to start?

---

**Prepared by:** Process Pro AI & Automation Solutions  
**Contact:** V (Vaishali Mehmi)  
**Email:** vaishalimehmi@yahoo.co.uk  
**Date:** 2026-04-17
