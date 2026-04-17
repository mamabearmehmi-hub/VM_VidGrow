---
name: Sandwich Shop Invoice Automation — Build Architecture
type: implementation-spec
status: ready-to-build
date: 2026-04-17
scope: Full 4-stage pipeline + testing + handover
timeline: 8 weeks (realistic, with buffer)
build-mode: Claude Code subagents (parallel execution)
---

# Build Architecture: Sandwich Shop Invoice System

## Tech Stack Decisions

| Layer | Component | Choice | Why |
|-------|-----------|--------|-----|
| **Input** | Invoice format | PDF + image (JPG/PNG) | Covers 95% of real invoices |
| **OCR** | Text extraction | Claude vision + Tesseract fallback | Vision handles layout; Tesseract handles complex scans |
| **Parsing** | Invoice structure | Structured JSON output from Claude | Deterministic, easy to validate |
| **Normalization** | Item matching | Fuzzy matching (fuzzywuzzy) + learning | Handles distributor variations |
| **Storage** | Database | Google Sheets (primary), SQLite (local) | Client familiar with Sheets; SQLite for offline testing |
| **Automation** | Scheduler | Google Apps Script + Claude Cowork | Native Sheets integration; serverless |
| **Reporting** | Analytics | Python pandas + templated Google Docs | Flexible, real data testing |
| **Dashboard** | UI | Google Data Studio (V1) | Low-code, auto-refreshes from Sheets |

---

## Stage 0: Ingest — Google Drive Monitor + Invoice Validation

**Goal:** Watch folder for new invoices, queue valid ones for extraction.

### Components

```
google-drive-monitor/
├── CLAUDE.md                 (agent identity: Drive monitor, error handler)
├── monitor.py               (watch folder, detect new files)
├── validator.py             (check: is PDF/image, >100KB, not duplicate)
└── runs/                    (audit trail: processed files, skipped files)
```

### Logic

```python
# Pseudocode
while True:
  new_files = list_google_drive_folder("invoices/inbox")
  for file in new_files:
    if is_invoice_format(file) and file_size > 100KB:
      hash = hash_file(file)
      if hash not in processed_list:
        queue_for_extraction(file)
        log_audit(file, "queued")
      else:
        log_audit(file, "duplicate_skipped")
    else:
      log_audit(file, "invalid_format")
```

### Effort
- Build monitor: 2 days
- Error handling: 1 day
- Testing: 1 day
- **Total: 4 days**

---

## Stage 1: Enrich — Invoice Parser + Item Normalization

**Goal:** Extract data from invoice, normalize item names, validate pricing.

### Components

```
invoice-parser/
├── CLAUDE.md                 (agent: invoice expert, 60/30/10 breakdown)
├── extractor.py             (Claude vision → JSON)
├── normalizer.py            (fuzzy match → master list)
├── distributor_rules.py      (learn patterns: "lettuce ice" → "Lettuce, Iceberg")
├── price_parser.py           (handle $/unit, $/case, tiered pricing)
├── ref/
│   └── master_items.json     (canonical item list: grows over time)
└── demo/
    └── sample_invoices/      (test PDFs from 3+ distributors)
```

### Logic

**Step 1: Extract**
```python
# Use Claude vision model
invoice_text = claude_vision(invoice_pdf)
structured = claude_structured_output(invoice_text, schema=InvoiceSchema)
# Output: {items: [{name, qty, unit_price, total_price}], vendor, date}
```

**Step 2: Normalize**
```python
canonical_items = load_master_list()
for item in extracted_items:
  matches = fuzzy_match(item.name, canonical_items, threshold=0.8)
  if matches:
    item.canonical_id = matches[0].id
    item.canonical_name = matches[0].name
  else:
    item.needs_human_review = True
    item.suggested_match = closest_fuzzy_match
```

**Step 3: Learn**
```python
# After human review, update rules
if human_corrected_match:
  distributor_rules[vendor][original_name] = canonical_name
  save_rules()  # Improve future matches
```

### Effort
- Extractor (Claude vision): 3 days
- Fuzzy matching engine: 4 days
- Distributor learning rules: 5 days
- Price parsing (complex logic): 4 days
- Testing on 20 real invoices: 3 days
- **Total: 19 days**

---

## Stage 2: Score & Validate — Deduplication + Anomaly Detection

**Goal:** Ensure data quality before storage.

### Components

```
validator/
├── CLAUDE.md                 (agent: quality gate keeper)
├── dedup.py                  (hash invoice → prevent double-entry)
├── anomaly_detector.py       (flag price changes >20% WoW)
├── quality_checker.py        (verify extracted vs. original invoice)
└── human_review_queue/       (flag items for human approval)
```

### Logic

```python
# Deduplication
invoice_hash = hash(vendor + date + items_list)
if invoice_hash in processed_hashes:
  status = "duplicate_skipped"
  skip_to_report()

# Anomaly detection
for item in items:
  prev_price = get_previous_price(item.id, item.vendor)
  price_change = (item.unit_price - prev_price) / prev_price
  if price_change > 0.20:
    flag_anomaly(item, price_change)
    queue_for_human_review()

# Quality check
if extracted_qty != invoice_qty or extracted_price != invoice_total:
  queue_for_human_review(reason="quantity_mismatch")
```

### Effort
- Deduplication: 2 days
- Anomaly detection: 3 days
- Human review UI: 1 day
- **Total: 6 days**

---

## Stage 3: Report — Google Sheets Storage + Analytics + Dashboard

**Goal:** Write data, generate insights, update dashboard.

### Components

```
reporting/
├── CLAUDE.md                 (agent: analytics expert)
├── sheets_writer.py          (append to master sheet, audit trail)
├── analytics.py              (monthly avg, weekly usage, trends)
├── email_reporter.py         (weekly email: costs, anomalies, trends)
├── dashboard_updater.py      (refresh Data Studio + HTML dashboard)
└── ref/
    └── report_templates.md   (email format, dashboard layout)
```

### Logic

**Append to Sheets**
```python
# Write to Google Sheets (append-only, audit trail)
data = {
  "date": invoice.date,
  "vendor": invoice.vendor,
  "item": item.canonical_name,
  "qty": item.qty,
  "unit_price": item.unit_price,
  "total_price": item.total_price,
  "extracted_at": datetime.now(),
  "invoice_id": invoice.hash
}
append_to_sheet("master_data", data)
log_audit("appended", data)
```

**Analytics**
```python
# Monthly average price per item
monthly_avg = df.groupby(['year_month', 'item'])['unit_price'].mean()

# Weekly usage (cases per item)
weekly_usage = df.groupby(['year_week', 'item'])['qty'].sum()

# Price trend
price_trend = df.groupby(['item', 'date']).agg({
  'unit_price': 'mean'
}).rolling(4).mean()  # 4-week moving avg

# Anomalies
anomalies = price_trend[price_trend.change > 0.20]
```

**Weekly Email**
```
Subject: Weekly Food Cost Report — {week_ending}

Top Items by Cost:
- Chicken Breast: $8.50/lb (↑5% from last week)
- Iceberg Lettuce: $1.20/head (↓2%)
- ...

Price Alerts:
- Chicken Breast: +$0.50 jump detected (investigate supplier)

Usage Trends:
- Lettuce down 15% (seasonal?)
- Protein spending up 8% (menu change?)
```

### Effort
- Google Sheets integration: 3 days
- Analytics engine: 5 days
- Email reporter: 2 days
- Dashboard updater: 3 days
- **Total: 13 days**

---

## Build Sequence (Parallel + Sequential)

### Week 1–2: Foundations (Parallel)
```
Agent 1: Stage 0 (Ingest)          [4 days]
Agent 2: Master item list setup     [2 days]
Agent 3: Google Sheets schema       [2 days]
─────────────────────────────────
Deliverable: Can ingest invoices, create empty Sheets
```

### Week 2–4: Core Engine (Parallel)
```
Agent 1: Invoice extractor         [3 days]
Agent 2: Fuzzy normalization       [4 days]
Agent 3: Distributor learning      [5 days]
Agent 4: Price parser              [4 days]
─────────────────────────────────
Deliverable: Extract 20 test invoices with 95%+ accuracy
```

### Week 4–5: Quality Gate
```
Deduplication + anomaly detection   [6 days]
Human review queue UI               [1 day]
─────────────────────────────────
Deliverable: Zero duplicates, all anomalies flagged
```

### Week 5–6: Reporting
```
Sheets writer + analytics           [8 days]
Email reporter                      [2 days]
Dashboard updater                   [3 days]
─────────────────────────────────
Deliverable: Live dashboard + weekly emails
```

### Week 6–8: Testing + Refinement + Handover
```
Run 20 real invoices end-to-end     [5 days]
Refine normalization (actual data)  [5 days]
Documentation + README              [3 days]
Client training + handover          [2 days]
─────────────────────────────────
Deliverable: Production-ready system
```

**Total: 8 weeks (61 business days)**

---

## Build Task Breakdown (Claude Code Subagents)

### Subagent 1: Drive Monitor (Week 1, 4 days)
**Task:** Build invoice ingestion pipeline
- Set up Google Drive API credentials
- Write monitor.py (watch folder, detect new files)
- Write validator.py (check format, dedupe)
- Test with 5 sample PDFs
- **Output:** Running monitor, audit log of processed files

### Subagent 2: Invoice Extractor (Week 2–3, 3 days)
**Task:** Build Claude vision → structured JSON
- Define InvoiceSchema (vendor, date, items, totals)
- Call Claude vision API on sample invoices
- Handle OCR failures gracefully
- Test on 3 different distributor formats
- **Output:** Extractor script, test results (accuracy %)

### Subagent 3: Fuzzy Normalizer (Week 3–4, 4 days)
**Task:** Build item name matching
- Create master_items.json (canonical names)
- Implement fuzzy matching (threshold tuning)
- Add manual review queue for unmatched items
- Test on 100+ distributor item names
- **Output:** Normalizer script, human review UI

### Subagent 4: Price Parser (Week 3–4, 4 days)
**Task:** Handle complex pricing logic
- Parse $/unit, $/case, bulk tiered pricing
- Extract from text (not just numbers)
- Flag ambiguous prices for review
- Test on 20 real invoices with varied pricing
- **Output:** Price parser script, ambiguity flags

### Subagent 5: Sheets Integration (Week 4–5, 3 days)
**Task:** Write to Google Sheets
- Set up Sheets API, authentication
- Implement append-only writer (no overwrites)
- Add audit trail (timestamp, invoice_id, source)
- Test with 50 row append
- **Output:** Writer script, audit log sample

### Subagent 6: Analytics Engine (Week 5–6, 5 days)
**Task:** Build reporting queries
- Monthly avg price per item
- Weekly usage by item
- Price trends (4-week moving avg)
- Anomaly detection (>20% changes)
- Test on sample data (realistic invoice mix)
- **Output:** Analytics module, sample reports

### Subagent 7: Email + Dashboard (Week 6, 5 days)
**Task:** Weekly reporting
- Email template generation
- Google Data Studio connection
- Dashboard refresh logic
- Test end-to-end (data → email + dashboard)
- **Output:** Report generator, live dashboard link

### Subagent 8: Testing + Refinement (Week 7–8, 10 days)
**Task:** End-to-end validation
- Run 20 real invoices through full pipeline
- Measure extraction accuracy, edge cases
- Refine normalizer rules based on failures
- Client testing + feedback loop
- **Output:** Refined system, documentation

---

## Success Criteria (Pre-Launch Checklist)

- [ ] Extraction accuracy: 98%+ on validation set (20 invoices, 3+ distributors)
- [ ] Zero duplicates on overlapping date ranges
- [ ] Dashboard updates within 1 hour of Sheets append
- [ ] Weekly email sends automatically every Monday 9 AM
- [ ] Master item list maintained by client (you provide UI to add/edit)
- [ ] All edge cases handled (no crashes, graceful failures)
- [ ] Audit trail complete (every decision logged)
- [ ] README and documentation client-readable
- [ ] Loom video recorded (10–15 min walkthrough)

---

## Files Delivered to Client

```
sandwich_shop_system/
├── README.md               (how to use, troubleshoot)
├── CLAUDE.md               (system identity, constraints, SLA)
├── run.py                  (orchestrator, entry point)
├── stages/
│   ├── 00_ingest/          (Drive monitor, validator)
│   ├── 01_enrich/          (Extractor, normalizer, price parser)
│   ├── 02_score/           (Dedup, anomalies, quality check)
│   └── 03_report/          (Sheets writer, analytics, email, dashboard)
├── ref/
│   ├── master_items.json   (editable by client)
│   ├── distributor_rules.json (learning engine)
│   └── report_templates.md
├── demo/                   (offline test mode)
│   ├── demo_invoices/      (sample PDFs)
│   └── demo_output.json
├── runs/                   (audit trail archive)
└── SUPPORT_CONTACT.txt     (V's email, Slack, SLA)
```

---

## Loom Video Script (10–15 min)

1. **Intro (1 min)** — "This is how we automate invoice processing for food distributors."
2. **Upload invoice (1 min)** — Drag PDF to Google Drive folder. Show monitor detecting it.
3. **Extraction (2 min)** — Show Claude extracting items, prices. Handle edge case (fuzzy match). Show human review for ambiguous items.
4. **Normalization (2 min)** — Show master list growing. Distributor rules learning from corrections.
5. **Storage (1 min)** — Show data flowing into Google Sheets. Audit trail visible.
6. **Reporting (2 min)** — Show weekly email generated automatically. Dashboard updating in real-time.
7. **Insights (2 min)** — Highlight price anomalies, usage trends, cost savings potential.
8. **CTA (1 min)** — "This is built for your business. Let's talk."

---

## Next Steps

1. **Freeze spec** — Confirm no scope creep
2. **Allocate Claude Code subagents** — Assign each stage to parallel agent
3. **Get test data** — Contact sandwich shop: "Send 5 real invoices for testing"
4. **Week 1 kickoff** — Set up Google Drive folder, spin up agents
5. **Weekly syncs** — Check progress Fridays

**Ready to lock in timeline and start Week 1?**
