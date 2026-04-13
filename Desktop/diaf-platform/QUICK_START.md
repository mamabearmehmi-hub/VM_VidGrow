# Quick Start (5 minutes)

For the impatient. Full guides: [README.md](./README.md), [CLIENT_ONBOARDING.md](./CLIENT_ONBOARDING.md)

## Install
```bash
./install.sh
```

## Configure
```bash
nano compliance-audit-client/.env
# Set: ANTHROPIC_API_KEY=sk-ant-...
```

## Test
```bash
cd compliance-audit-client
./run_demo.sh
```

You should see:
- ✓ 4 sample documents processed
- ✓ Risk score calculated
- ✓ Recommendation (approve/review/reject)

## Web UI
```bash
streamlit run compliance-audit-client/src/compliance_audit/ui/streamlit_app.py
```

Open http://localhost:8501

## CLI
```bash
compliance-audit --folder ./compliance-audit-client/demo/sample_client_folder
```

---

## What Is This?

- **diaf-core**: Reusable library for document extraction + validation (Python package)
- **compliance-audit-client**: Example client project (CLI + web UI)
- **You own everything**: No vendor lock-in, your AI subscription, your infrastructure

## How It Works

```
Document → Classify → Extract → Validate → Score → Recommend
           (rules)    (Claude)  (rules)    (rules)  (threshold)
```

Result: structured data + risk score (0.0–1.0) with explainable rules.

## Customize

Edit `compliance-audit-client/config/compliance-rules.yaml`:
```yaml
validation:
  amount_tolerance_pence: 1      # ±£0.01
  company_similarity_threshold: 0.8  # 80% fuzzy
  date_tolerance_days: 7         # ±7 days
risk_scoring:
  thresholds:
    approve: 0.15
    review: 0.6
```

Re-run demo: `./run_demo.sh` → see updated scores

## Build Your Own

Want to use this for a different use case? See:
- [diaf-core/docs/EXTENDING.md](./diaf-core/docs/EXTENDING.md) — Add document types, custom plugins
- [diaf-core/docs/ARCHITECTURE.md](./diaf-core/docs/ARCHITECTURE.md) — Understand the design

## Troubleshooting

**"API error"**: Check API key in `.env` and verify it's not mocked or expired

**"Extraction failed"**: Some documents may not match rules. See demo with `--verbose` flag

**"Want to use my own rules?"**: Edit `config/compliance-rules.yaml` and re-run demo

---

**Next**: Read [CLIENT_ONBOARDING.md](./CLIENT_ONBOARDING.md) for deeper integration (Google Drive, custom workflows, team training)
