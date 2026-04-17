# Product Catalog — Retail Invoice Automation

**Product:** Retail Audit Client  
**Built on:** DIAF Core (Document Intelligence & Compliance Framework)  
**Status:** Production-ready, tested, documented  
**Date:** 2026-04-17

---

## Product Summary

Automated invoice processing system for retail businesses. Extracts data from supplier invoices (PDF/image), normalizes items, detects price anomalies, reports to Google Sheets. Works with any retail vertical.

---

## SKUs (What You Sell)

### SKU-001: Standard Handover
| | |
|---|---|
| **What** | Configured system + 3-session onboarding + handover docs |
| **For** | Single-location retail (sandwich shop, cafe, restaurant) |
| **Price** | £8,000 |
| **Timeline** | 1 week (3 sessions) |
| **Includes** | Custom ref data, Google Drive/Sheets setup, training Loom, SUPPORT_CONTACT.txt |
| **Margin** | ~60% (reuse DIAF core, customize data only) |

### SKU-002: Standard Handover + Dashboard
| | |
|---|---|
| **What** | SKU-001 + interactive Google Data Studio dashboard |
| **For** | Retail businesses wanting visual cost trends |
| **Price** | £10,000 |
| **Timeline** | 2 weeks |
| **Includes** | Everything in SKU-001 + custom dashboard |
| **Margin** | ~55% |

### SKU-003: Multi-Location Rollout
| | |
|---|---|
| **What** | SKU-001 deployed to 3-5 locations |
| **For** | Chain restaurants, franchise operations |
| **Price** | £20,000 |
| **Timeline** | 4 weeks |
| **Includes** | Per-location config, consolidated reporting, training per site |
| **Margin** | ~65% (template reuse) |

### SKU-004: Annual Retainer
| | |
|---|---|
| **What** | Monthly maintenance + quarterly reviews |
| **For** | All clients post-handover |
| **Price** | £800/month (£9,600/year) |
| **Includes** | Bug fixes, threshold adjustments, master list updates, quarterly review |
| **Margin** | ~80% (mostly monitoring) |

---

## Revenue Model

| Year | Scenario A (3 clients) | Scenario B (5 clients) | Scenario C (10 clients) |
|---|---|---|---|
| **Handover** | £24,000 | £40,000 | £80,000 |
| **Retainer** | £28,800 | £48,000 | £96,000 |
| **Upsells** | £6,000 | £10,000 | £20,000 |
| **Year 1 Total** | **£58,800** | **£98,000** | **£196,000** |

---

## Target Verticals

| Vertical | Products | Suppliers | Complexity | Deal Size |
|---|---|---|---|---|
| **Sandwich Shop** | 15-20 | 5-8 | Low | £8k |
| **Restaurant** | 50-100 | 10-15 | Medium | £10k |
| **Cafe/Bakery** | 30-40 | 8-10 | Medium | £8k |
| **Grocery Store** | 200+ | 20+ | High | £15k |
| **Catering Company** | 80-150 | 15-20 | High | £12k |
| **Hotel F&B** | 100-200 | 15-25 | High | £15k |

---

## Competitive Positioning

| Feature | Us | Generic OCR SaaS | Manual Bookkeeper |
|---|---|---|---|
| **Setup time** | 1 week | 2-4 weeks | N/A |
| **Accuracy** | 98%+ | 85-90% | 95% (human error) |
| **Cost/year** | £17,600 | £3,600-12,000 | £15,000-25,000 |
| **Customization** | Full (edit JSON) | Limited | Full (manual) |
| **Anomaly detection** | Automatic | None | Manual review |
| **Audit trail** | Immutable logs | Basic | None |
| **Scales to volume** | Unlimited | Unlimited | Doesn't scale |
| **Learning** | Improves over time | Static | Person-dependent |

---

## Upsell Path

```
Handover (£8k)
  → Dashboard (£2k)
  → Inventory integration (£3k)
  → Supplier negotiation playbook (£1k)
  → Multi-location (£5k+)
  → Custom report templates (£1.5k)
  → API integration with POS (£5k)
```

---

## Sales Process

1. **Inquiry** → Client finds us (Upwork, referral, Loom demo)
2. **Discovery** → 30-min call. Understand their invoices, suppliers, volume.
3. **Proposal** → Send sandwich_shop_invoice_audit.md (customized for their business)
4. **Demo** → Run Loom video showing live extraction on sample invoice
5. **SOW** → Sign statement of work (scope, timeline, price)
6. **Onboarding** → 3 sessions over 1 week (see CLIENT_ONBOARDING.md)
7. **Go-live** → System running autonomously
8. **Retainer** → Monthly maintenance + quarterly reviews

---

## Demo Assets (For Sales)

| Asset | Location | Purpose |
|---|---|---|
| Sample invoice (text) | `demo/sample_invoice_001.txt` | Show extraction capability |
| Sample invoice (text) | `demo/sample_invoice_002.txt` | Show multi-vendor handling |
| Demo run output | `data/invoice_data.json` | Show structured output |
| Audit trail | `runs/*.json` | Show compliance/logging |
| Client proposal | `COACHING_PORTFOLIO/07-adapters/sandwich_shop_invoice_audit.md` | Send to prospects |
| Build architecture | `COACHING_PORTFOLIO/07-adapters/sandwich_shop_build_architecture.md` | Technical credibility |
| Loom script | Build architecture doc (Part: Loom Video Script) | Record demo video |

---

## Reuse & Recycle Guide

### To sell to new client:
```bash
# 1. Copy template
cp -r RETAIL_AUDIT_CLIENT/ NEW_CLIENT_AUDIT/

# 2. Edit 3 files (no code changes)
edit ref/master_items.json      # Their products
edit ref/vendor_catalog.json    # Their suppliers
edit config/retail-rules.yaml   # Their thresholds

# 3. Test with their sample invoices
python main.py --demo --files path/to/their/invoice.pdf

# 4. Connect their Google Drive
# Follow SETUP_GUIDE.md

# 5. Go live
```

**Time per new client: 2-3 hours customization**

---

## File Index (Everything In This Product)

### Core System (Don't Edit)
- `main.py` — Orchestrator
- `stages/stage_00_ingest.py` — File validation + dedup
- `stages/stage_01_enrich.py` — Extraction + normalization
- `stages/stage_02_score.py` — Anomaly detection + scoring
- `stages/stage_03_report.py` — Storage + analytics
- `integrations/google_drive_monitor.py` — Drive folder watcher
- `integrations/google_sheets_writer.py` — Sheets append
- `requirements.txt` — Dependencies

### Client-Editable (Safe To Modify)
- `config/retail-rules.yaml` — Thresholds, email, doc types
- `ref/master_items.json` — Product catalog
- `ref/vendor_catalog.json` — Supplier directory

### Documentation (Read Only)
- `README.md` — Usage + troubleshooting
- `CLAUDE.md` — Agent identity + constraints
- `SETUP_GUIDE.md` — Google Drive integration
- `SUPPORT_CONTACT.txt` — SLA + escalation
- `CLIENT_ONBOARDING.md` — 3-session onboarding process
- `DELIVERY_SUMMARY.md` — What was built + next steps
- `CUSTOMIZATION_TEMPLATE.md` — How to adapt for new clients
- `PRODUCT_CATALOG.md` — This file (pricing, SKUs, sales process)

### Demo & Testing
- `demo/sample_invoice_001.txt` — Chilled Foods Ltd invoice
- `demo/sample_invoice_002.txt` — Fresh Produce Ltd invoice
- `data/invoice_data.json` — Output data
- `runs/*.json` — Audit trail

---

*Process Pro AI & Automation Solutions*  
*Built to sell. Built to scale. Built to last.*
