# Retail Audit Client — Quick Start

Automated invoice processing system. Extracts data, normalizes items, detects anomalies, reports to Google Sheets.

Built on DIAF core. Customizable for any retail use case (sandwich shop, restaurant, retail chain).

---

## Setup (5 minutes)

### 1. Install dependencies
```bash
cd RETAIL_AUDIT_CLIENT
pip install pyyaml -q
```

### 2. Load sample data
All reference files pre-loaded:
- `config/retail-rules.yaml` — thresholds + doc types
- `ref/master_items.json` — 10 canonical items (sandwich shop)
- `ref/vendor_catalog.json` — 10 suppliers
- `demo/sample_invoice_*.txt` — 2 test invoices

### 3. Run demo (offline)
```bash
python main.py --demo --files demo/sample_invoice_001.txt demo/sample_invoice_002.txt
```

Expected output:
```
[RETAIL AUDIT CLIENT] Initialized. Demo mode: True

[STAGE 0] Ingesting 2 files...
  → 2 files validated, 0 skipped
  
[STAGE 1] Enriching 2 documents...
  → 2 documents enriched, 9 items normalized

[STAGE 2] Scoring 2 documents...
  → 0 duplicates detected, 0 anomalies

[STAGE 3] Reporting 2 documents...
  → 11 rows appended to data/invoice_data.json

[SUCCESS] Pipeline complete.

============================================================
INVOICE AUDIT SUMMARY
============================================================
{
  "invoices_processed": 2,
  "total_invoice_amount": "£168.54",
  "unique_items": 6,
  "unique_vendors": 2,
  "top_items_by_spend": [
    {"item": "Chicken Breast", "total_spend": "£85.00"},
    {"item": "Cheese, Cheddar", "total_spend": "£20.40"}
  ]
}
```

Data saved to: `data/invoice_data.json`

---

## Real-World Usage (With Google Drive + Sheets)

### Step 1: Set up Google Drive folder
1. Create folder in your Google Drive: `SandwichShop/Invoices/Inbox`
2. Share folder with service account (get from V)
3. Save credentials as `.env` file:
   ```
   GOOGLE_DRIVE_CREDENTIALS=<path-to-json>
   GOOGLE_SHEETS_SPREADSHEET_ID=<spreadsheet-id>
   ```

### Step 2: Upload invoices
1. Export invoices from suppliers as PDF
2. Upload to Google Drive `SandwichShop/Invoices/Inbox`
3. System monitors folder every hour (scheduled task)

### Step 3: Monitor results
1. Processed invoices auto-move to `SandwichShop/Invoices/Processed`
2. Data appended to Google Sheets (auto-refresh)
3. Weekly email every Monday 9 AM with cost summary + alerts

---

## Customization (For New Retail Client)

### Add items to master list
Edit `ref/master_items.json`. Add new product:
```json
{
  "id": "SKU_011",
  "name": "Coffee, Ground",
  "category": "Beverages",
  "unit": "lbs",
  "suppliers": ["Wholesale Foods"],
  "typical_price": 12.50,
  "price_range_low": 11.00,
  "price_range_high": 14.00
}
```

### Add suppliers
Edit `ref/vendor_catalog.json`. Add new vendor:
```json
{
  "id": "VENDOR_011",
  "canonical_name": "Coffee Direct",
  "aliases": ["CoffeeDirect", "Coffee"],
  "category": "Beverages",
  "region": "UK Wide",
  "contact": "orders@coffeeDirect.co.uk"
}
```

### Adjust thresholds
Edit `config/retail-rules.yaml`:
```yaml
risk_scoring:
  anomaly_detection:
    price_change_tolerance: 0.15  # Change from 20% to 15%
```

### Change output email
Edit `config/retail-rules.yaml`:
```yaml
output:
  email_recipient: "newowner@business.com"
```

---

## Pipeline Stages

| Stage | Input | Output | Time |
|-------|-------|--------|------|
| **0. Ingest** | PDF/image files | Validated file list | 1s per file |
| **1. Enrich** | Files | Extracted + normalized data | 3s per invoice (Claude vision) |
| **2. Score** | Extracted data | Risk scores + anomaly flags | 1s per invoice |
| **3. Report** | Scored docs | Google Sheets append + analytics | 2s per batch |

---

## Troubleshooting

### No invoices processed
- Check file format (must be .pdf, .jpg, .png, .txt)
- Check file size (must be >50KB)
- Check for duplicates (see `ref/processed_hashes.json`)

### Extraction confidence low (<0.8)
- Item goes to human review queue
- Edit item name in invoice or add alias to `vendor_catalog.json`
- Re-run stage 1

### Price anomaly detected
- System flags >20% WoW changes
- Check `config/retail-rules.yaml` to adjust threshold
- Add historical context (supplier changed pricing)

### Google Sheets not updating
- Verify credentials in `.env`
- Check Sheets folder permissions (service account needs write access)
- See logs in `runs/` folder for detailed errors

---

## Files & Structure

```
RETAIL_AUDIT_CLIENT/
├── main.py                 Entry point
├── stages/
│   ├── stage_00_ingest.py  Load + validate files
│   ├── stage_01_enrich.py  Extract + normalize data
│   ├── stage_02_score.py   Dedup + anomaly detection
│   └── stage_03_report.py  Report + storage
├── config/
│   └── retail-rules.yaml   Thresholds + settings
├── ref/
│   ├── master_items.json   Product catalog (EDIT THIS)
│   ├── vendor_catalog.json Supplier list (EDIT THIS)
│   └── processed_hashes.json  Deduplication log
├── data/
│   └── invoice_data.json   Output data (appended)
├── runs/
│   └── [stage]_[date].json Immutable audit trail
└── demo/
    └── sample_invoice_*.txt Test invoices
```

---

## SLA & Support

**Issues or questions?**
- Email: vaishalimehmi@yahoo.co.uk
- Response time: P1 (system down) = 4 hours, P2 (degraded) = 24 hours
- Check audit logs: `runs/` folder (every decision logged)

---

## Next: Production Deployment

Ready to go live?
1. Set up Google Drive folder + credentials
2. Configure your vendors/items (edit `ref/*.json`)
3. Run against real invoices
4. Monitor for 1 week (accuracy check)
5. Enable weekly email reports

**Accuracy target:** 98%+ on validation set (20 invoices, 3+ distributors)

---

*Built for Process Pro AI & Automation Solutions*  
*Customizable. Production-grade. Extensible.*
