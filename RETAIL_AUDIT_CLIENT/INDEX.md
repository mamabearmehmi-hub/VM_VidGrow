# RETAIL AUDIT CLIENT — Master Index

Quick reference for everything in this product. Use to navigate, onboard clients, or prepare demos.

---

## For You (V — Internal)

| Doc | Purpose | When to Use |
|---|---|---|
| [PRODUCT_CATALOG.md](./PRODUCT_CATALOG.md) | SKUs, pricing, revenue model, sales process | Pricing a deal, pitching |
| [CUSTOMIZATION_TEMPLATE.md](./CUSTOMIZATION_TEMPLATE.md) | How to adapt for new clients | Onboarding new client |
| [DELIVERY_SUMMARY.md](./DELIVERY_SUMMARY.md) | What was built + test results | Quick reference |
| [CLIENT_ONBOARDING.md](./CLIENT_ONBOARDING.md) | 3-session onboarding process | Running onboarding |

## For Client (External)

| Doc | Purpose | When to Share |
|---|---|---|
| [README.md](./README.md) | How to use system | At handover |
| [SETUP_GUIDE.md](./SETUP_GUIDE.md) | Google Drive/Sheets integration | At Session 1 |
| [SUPPORT_CONTACT.txt](./SUPPORT_CONTACT.txt) | SLA + escalation path | At handover |
| [CLAUDE.md](./CLAUDE.md) | Agent identity + constraints | At handover |

## Technical (Code)

| File | Stage | Purpose |
|---|---|---|
| main.py | All | Orchestrator, entry point |
| stages/stage_00_ingest.py | 0 | Load + validate files |
| stages/stage_01_enrich.py | 1 | Extract + normalize data |
| stages/stage_02_score.py | 2 | Dedup + anomaly detection |
| stages/stage_03_report.py | 3 | Storage + analytics |
| integrations/google_drive_monitor.py | — | Google Drive watcher |
| integrations/google_sheets_writer.py | — | Google Sheets append |

## Configuration (Client-Editable)

| File | What | Edit Frequency |
|---|---|---|
| config/retail-rules.yaml | Thresholds, email, doc types | Rarely (setup once) |
| ref/master_items.json | Product catalog (10 items) | Monthly (add products) |
| ref/vendor_catalog.json | Supplier directory (10 vendors) | Quarterly (add suppliers) |

## Demo & Testing

| File | Purpose |
|---|---|
| demo/sample_invoice_001.txt | Chilled Foods Ltd sample |
| demo/sample_invoice_002.txt | Fresh Produce Ltd sample |
| data/invoice_data.json | Output data (appended) |
| runs/*.json | Immutable audit trail |

## Cross-References (Portfolio)

| Related Asset | Location | Purpose |
|---|---|---|
| Client Proposal | COACHING_PORTFOLIO/07-adapters/sandwich_shop_invoice_audit.md | Send to prospects |
| Build Architecture | COACHING_PORTFOLIO/07-adapters/sandwich_shop_build_architecture.md | Technical credibility |
| Adapters Hub | COACHING_PORTFOLIO/07-adapters/index.html | Portfolio navigation |
| DIAF Platform | ~/Desktop/diaf-platform/ | Parent framework |

---

**Quick Commands:**
```bash
# Demo run
python main.py --demo --files demo/sample_invoice_001.txt demo/sample_invoice_002.txt

# Check output
cat data/invoice_data.json

# Check audit logs
ls -lh runs/

# Clone for new client
cp -r RETAIL_AUDIT_CLIENT/ NEW_CLIENT_AUDIT/
```
