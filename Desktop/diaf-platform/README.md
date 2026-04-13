# DIAF Platform — Document Intelligence & Compliance Framework

Production-grade document processing platform for extracting, validating, and scoring multi-document workflows.

**Two layers:**
- **diaf-core**: Reusable library for document extraction, validation, and risk scoring (60% infrastructure, 30% rules, 10% AI)
- **compliance-audit-client**: Reference implementation for document compliance auditing with Google Drive integration

## Quick Start (3 commands)

```bash
# 1. Clone and setup
git clone <repo> && cd diaf-platform
./install.sh

# 2. Run demo (reads sample documents)
cd compliance-audit-client
./run_demo.sh

# 3. Open web UI
# → Streamlit dashboard at http://localhost:8501
```

## What It Does

### Extract
- Multi-document upload (PDF, TXT)
- Automatic classification (invoice, receipt, contract, compliance docs)
- Structured field extraction with confidence scoring

### Validate
- Cross-document amount matching (±£0.01)
- Company name fuzzy matching (80%+ threshold)
- Date reconciliation (±7 days)
- Currency validation

### Score & Recommend
- Deterministic risk scoring (0.0–1.0)
- Audit-friendly decision thresholds:
  - **≤0.15**: Approve
  - **0.15–0.6**: Review required
  - **>0.6**: Reject
- Explainable rules (no black-box AI)

### Report
- AI summary of extracted data + validation issues
- JSON response with confidence intervals
- Compliance status per document

---

## Architecture

### diaf-core (Library)
- **diaf/agents/**: Classifier, extractor, summariser
- **diaf/engine/**: Rule-based validator, deterministic scorer
- **diaf/services/**: OpenAI / Anthropic LLM client (provider-agnostic)
- **diaf/schemas/**: Pydantic models for financial, contract, custom docs
- **diaf/plugins/**: Base classes for custom input/output/compliance integrations

**Installation:**
```bash
pip install ./diaf-core
```

**Usage:**
```python
from diaf import process_documents, validate, score, recommend_action

result = await process_documents(
    files=[...],
    document_types=['invoice', 'receipt'],
    llm_provider='anthropic'  # or 'openai'
)

validation = await validate(result.documents)
risk_score = score(result.extracted, validation.issues)
action = recommend_action(risk_score)  # approve, review, reject
```

### compliance-audit-client (Reference Implementation)
- **CLI**: `compliance-audit --folder ./documents --config ./config/rules.yaml`
- **Web UI**: Streamlit dashboard with live audit, result export
- **Integrations**:
  - **LocalFolder**: Demo/testing (reads `.txt` files)
  - **GoogleDrive**: Production (reads docs from Drive folder, requires service account)
  - **GoogleSheets**: Export audit results to shared sheet

**Installation:**
```bash
pip install -e ./compliance-audit-client
```

**Configuration:**
Edit `config/compliance-rules.yaml`:
```yaml
required_documents:
  - type: driver_license
    expiration_window_days: 1825  # ~5 years
  - type: proof_of_address
    expiration_window_days: 365
```

---

## For Clients: Build Your Own Use Case

The platform is designed for extension. Create a new project directory:

```
my-audit-client/
  ├── src/my_audit/
  │   ├── integrations/
  │   │   ├── mydb.py          # CustomDatabasePlugin
  │   │   └── myreport.py      # CustomReportPlugin
  │   ├── config.py
  │   └── main.py
  ├── config/
  │   └── rules.yaml           # Custom audit rules
  └── pyproject.toml
```

**Example: Add custom output plugin**
```python
from diaf.plugins import BaseOutputPlugin

class MyReportPlugin(BaseOutputPlugin):
    def export(self, results: ProcessingResult, path: str):
        # Your custom export logic (Slack, database, webhook, etc.)
        pass
```

See [`diaf-core/docs/EXTENDING.md`](./diaf-core/docs/EXTENDING.md) for step-by-step guidance.

---

## Configuration

### Environment Variables
```bash
# LLM Provider
LLM_PROVIDER=anthropic        # or 'openai'
ANTHROPIC_API_KEY=sk-ant-...  # Your API key
# LLM_OPENAI_API_KEY=sk-...   # (if using OpenAI)

# Model selection
LLM_MODEL=claude-haiku-4-5-20251001

# File limits
MAX_FILE_SIZE_MB=10
```

### Rules Configuration (YAML)
```yaml
validation:
  amount_tolerance_pence: 1      # ±£0.01
  company_similarity_threshold: 0.8
  date_tolerance_days: 7

risk_scoring:
  high_threshold: 0.4
  medium_threshold: 0.2
  thresholds:
    approve: 0.15
    review: 0.6
```

---

## Deployment

### Local Development
```bash
# Install Python 3.11+
python3.11 -m venv .venv
source .venv/bin/activate

# Install both packages in editable mode
pip install -e ./diaf-core
pip install -e ./compliance-audit-client

# Run tests
pytest diaf-core/tests -v
pytest compliance-audit-client/tests -v

# Start CLI or web UI
compliance-audit --help
streamlit run compliance-audit-client/src/compliance_audit/ui/streamlit_app.py
```

### Production (Docker / Cloud)
See [`compliance-audit-client/docs/DEPLOYMENT.md`](./compliance-audit-client/docs/DEPLOYMENT.md) for Heroku, AWS Lambda, or containerized deployments.

---

## Testing

**Unit tests (no API key needed):**
```bash
pytest diaf-core/tests -v -k "not Integration"
```

**Integration tests (requires API key):**
```bash
pytest diaf-core/tests -v
```

**Manual validation:**
```bash
cd compliance-audit-client
./run_demo.sh        # Loads sample documents, runs audit, displays results
```

---

## Documentation

- **[Architecture](./diaf-core/docs/ARCHITECTURE.md)** — Design principles, 60/30/10 breakdown, extension points
- **[Extending DIAF](./diaf-core/docs/EXTENDING.md)** — Add document types, custom validators, plugins
- **[Client Setup](./compliance-audit-client/docs/SETUP.md)** — Installation, configuration, first run
- **[Operations Runbook](./compliance-audit-client/docs/RUNBOOK.md)** — Daily usage, troubleshooting, scheduling
- **[Training SOP](./compliance-audit-client/docs/TRAINING.md)** — Client team onboarding, dashboard navigation

---

## Support

**Issues or questions?**
- Read docs in `diaf-core/docs/` and `compliance-audit-client/docs/`
- Check sample config at `compliance-audit-client/config/compliance-rules.yaml`
- Review test cases: `diaf-core/tests/`, `compliance-audit-client/tests/`

**Local testing:**
```bash
# Paste sample document into Streamlit UI, or use:
compliance-audit --folder ./compliance-audit-client/demo/sample_client_folder
```

---

## License & Attribution

Built with [FastAPI](https://fastapi.tiangolo.com), [Anthropic Claude](https://claude.ai), [Pydantic](https://pydantic-ai.jina.ai), [Streamlit](https://streamlit.io).

Designed for financial services, compliance, and document-heavy workflows.
