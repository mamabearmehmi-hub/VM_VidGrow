# DIAF Platform Deployment Guide

Production deployment and client onboarding checklist.

## Pre-Deployment Checklist

### 1. Repository Setup
- [ ] Fork or clone the repository
- [ ] Create a private GitHub/GitLab repo for your instance
- [ ] Set up branch protection on `main` (require PR reviews)
- [ ] Configure GitHub Actions for CI/CD (optional, see [CI/CD Setup](#cicd-setup))

### 2. Environment & Secrets
- [ ] Create `.env` file in `compliance-audit-client/` with API keys (don't commit)
- [ ] Add `.env` to `.gitignore` (already configured)
- [ ] For production, use a secrets manager:
  - **AWS**: Secrets Manager or Parameter Store
  - **GCP**: Secret Manager
  - **Azure**: Key Vault
  - **Local/Docker**: Environment variables via CI/CD or startup script

### 3. Testing
- [ ] Run full test suite: `pytest diaf-core/tests -v`
- [ ] Run demo: `./compliance-audit-client/run_demo.sh`
- [ ] Validate extraction on sample documents (invoices, receipts, contracts)
- [ ] Test validation rules with edge cases (mismatched amounts, dates, companies)
- [ ] Verify confidence scoring is auditable (all scores derived from rules)

### 4. Documentation & Training
- [ ] Review [`diaf-core/docs/ARCHITECTURE.md`](./diaf-core/docs/ARCHITECTURE.md) — understand 60/30/10 principle
- [ ] Review [`compliance-audit-client/docs/TRAINING.md`](./compliance-audit-client/docs/TRAINING.md) — client SOP
- [ ] Review [`compliance-audit-client/docs/RUNBOOK.md`](./compliance-audit-client/docs/RUNBOOK.md) — operational procedures
- [ ] Prepare custom rules config (`config/compliance-rules.yaml`) for your use case

---

## Deployment Scenarios

### Local Development
No special setup needed. Run `./install.sh` and follow the output.

```bash
# After install.sh:
cd compliance-audit-client
./run_demo.sh              # Test with sample documents

streamlit run src/compliance_audit/ui/streamlit_app.py  # Web UI (http://localhost:8501)
# or
compliance-audit --folder ./demo/sample_client_folder   # CLI
```

### Docker (Containerized)

**Dockerfile (create at repo root):**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Copy requirements and install
COPY diaf-core/pyproject.toml diaf-core/
COPY compliance-audit-client/pyproject.toml compliance-audit-client/
RUN pip install --no-cache-dir ./diaf-core ./compliance-audit-client

# Copy source code
COPY . .

# Environment (pass via -e or env file)
ENV LLM_PROVIDER=anthropic

# Run Streamlit
CMD ["streamlit", "run", "compliance-audit-client/src/compliance_audit/ui/streamlit_app.py", \
     "--server.port=8501", "--server.address=0.0.0.0"]
```

**Build and run:**
```bash
docker build -t diaf-platform .
docker run -p 8501:8501 \
  -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
  -e LLM_PROVIDER=anthropic \
  diaf-platform
```

### AWS Lambda (Event-Driven)

For serverless document processing, deploy the core extraction logic to Lambda:

**Lambda handler (`lambda_handler.py`):**
```python
import json
from diaf import process_documents, recommend_action

async def lambda_handler(event, context):
    """
    Expects event.body with files and texts.
    Returns ProcessingResult as JSON.
    """
    try:
        files = event.get('files', [])
        texts = event.get('texts', [])
        
        result = await process_documents(
            files=files,
            texts=texts,
            llm_provider='anthropic'
        )
        
        action = recommend_action(result.risk_score)
        
        return {
            'statusCode': 200,
            'body': json.dumps({
                'documents': result.documents,
                'validation': result.validation,
                'risk_score': result.risk_score,
                'action': action
            })
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
```

**Deploy with AWS SAM:**
```bash
# Create template.yaml (see AWS docs)
sam build
sam deploy --guided
```

### Heroku (PaaS)

**Procfile (create at repo root):**
```
web: cd compliance-audit-client && streamlit run src/compliance_audit/ui/streamlit_app.py --server.port=$PORT
```

**Config vars:**
```bash
heroku config:set ANTHROPIC_API_KEY=sk-ant-...
heroku config:set LLM_PROVIDER=anthropic
heroku config:set LLM_MODEL=claude-haiku-4-5-20251001
```

**Deploy:**
```bash
heroku login
heroku create my-diaf-app
git push heroku main
```

---

## Google Drive Integration (Production)

For reading documents from Google Drive and exporting results to Google Sheets:

### 1. Create Google Service Account

```bash
# Go to https://console.cloud.google.com
# 1. Create new project: "DIAF Platform"
# 2. Enable APIs: Google Drive API, Google Sheets API
# 3. Create service account: "diaf-automation"
# 4. Create JSON key, download to: compliance-audit-client/config/service-account.json
# 5. Share Google Drive folder with service account email (diaf-automation@...iam.gserviceaccount.com)
# 6. Share Google Sheet with same service account email
```

### 2. Update Environment

```bash
# In compliance-audit-client/.env:
GOOGLE_SERVICE_ACCOUNT_JSON=./config/service-account.json
GOOGLE_DRIVE_FOLDER_ID=1abc...xyz  # From Drive URL: /drive/folders/1abc...xyz
GOOGLE_SHEETS_ID=1abc...xyz        # From Sheets URL: /spreadsheets/d/1abc...xyz
```

### 3. Test Integration

```bash
cd compliance-audit-client

# Export to CLI (reads from Drive, prints results)
compliance-audit --drive

# Export results to Sheets
# → Automatically appends rows to Google Sheet
```

---

## Monitoring & Logging

### Local / Docker
```bash
# View logs
docker logs <container-id>

# Or from inside container:
tail -f diaf.log
```

### AWS CloudWatch
```bash
# View Lambda logs
aws logs tail /aws/lambda/diaf-processor --follow
```

### Error Tracking (Optional)
Integrate with Sentry:

```python
import sentry_sdk
from diaf import process_documents

sentry_sdk.init("https://your-sentry-dsn")

result = await process_documents(...)
```

---

## Performance Tuning

### Throughput
- **Concurrent documents**: Default is 3 (FastAPI max_workers)
- **Increase**: Set `MAX_WORKERS=10` in `.env` for higher throughput
- **Trade-off**: Higher values = more API calls to LLM, higher costs

### Latency
- **Cold start** (~3s): First request initializes LLM client
- **Warm requests** (~500ms): Document extraction + validation
- **Bottleneck**: Usually LLM API latency, not local processing

### Cost Optimization
- **Use Haiku** (cheapest): `LLM_MODEL=claude-haiku-4-5-20251001` (~$0.80/M tokens)
- **Batch processing**: Run compliance audit once daily, not per-document
- **Cache results**: Don't re-extract already-processed documents

---

## Troubleshooting

### API Key Issues
```bash
# Verify key is loaded
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print(os.getenv('ANTHROPIC_API_KEY'))"

# Should output: sk-ant-...
```

### PDF Parsing Failures
- Check file is valid PDF: `pdfplumber` might skip encrypted PDFs
- Fallback to OCR if needed (use `pytesseract` plugin)

### Validation Rule Mismatches
- Review `config/compliance-rules.yaml` thresholds
- Run with `--verbose` to see rule-by-rule scoring
- Check `diaf-core/tests/test_validator.py` for validation examples

### Google Drive Permissions
```bash
# Verify service account has Drive access
python -c "
from compliance_audit.integrations.drive import GoogleDrivePlugin
plugin = GoogleDrivePlugin()
files = plugin.list_files()
print(f'Found {len(files)} files in Drive')
"
```

---

## Security Best Practices

1. **Never commit `.env`** — already in `.gitignore`
2. **Rotate API keys** regularly (quarterly minimum)
3. **Use service accounts** for Google Drive (not personal credentials)
4. **Restrict Google Drive folder** to service account only
5. **Enable audit logging** for compliance (extract → validate → score is fully auditable)
6. **Validate file uploads** — check file size, type, virus scan (optional)
7. **Sanitize output** — results contain extracted PII, secure accordingly

---

## Support & Issues

**Common questions:**
- **"Why isn't my document being classified?"** → Check `diaf-core/tests/test_classifier.py`, ensure document has 2+ keywords
- **"Why is the confidence low?"** → Check two-layer scoring: LLM confidence + format validation
- **"How do I add a new rule?"** → See `diaf-core/docs/EXTENDING.md` for custom validators

**Debugging:**
```bash
# Enable verbose logging
export LOG_LEVEL=DEBUG

# Run compliance audit with detailed output
compliance-audit --folder ./demo/sample_client_folder --verbose

# Check extraction output
python -c "
import json
from diaf import process_documents

result = await process_documents(files=['invoice.pdf'])
print(json.dumps(result.dict(), indent=2))
"
```

---

## Updates & Maintenance

### Upgrade diaf-core
```bash
cd diaf-core
git pull origin main
pip install -e .
pytest tests -v
```

### Add Custom Rules
Edit `compliance-audit-client/config/compliance-rules.yaml`:
```yaml
validation:
  amount_tolerance_pence: 1        # Stricter: £0.01 precision
  company_similarity_threshold: 0.9  # Stricter: 90% match
  date_tolerance_days: 3           # Stricter: ±3 days
```

### Create Custom Plugin
Follow [`diaf-core/docs/EXTENDING.md`](./diaf-core/docs/EXTENDING.md):
```python
from diaf.plugins import BaseCompliancePlugin

class MyCompliancePlugin(BaseCompliancePlugin):
    def check(self, result: ProcessingResult) -> List[ComplianceIssue]:
        # Your custom checks
        pass
```

---

## Success Criteria

Before going to production:

- [ ] All tests passing: `pytest diaf-core/tests compliance-audit-client/tests -v`
- [ ] Demo runs without errors: `./compliance-audit-client/run_demo.sh`
- [ ] Sample documents extract correctly with ≥80% confidence on known fields
- [ ] Validation rules match business requirements (±£0.01, 80% fuzzy match, ±7 days)
- [ ] Risk scoring aligns with audit thresholds (approve ≤0.15, review 0.15–0.6, reject >0.6)
- [ ] Team trained on runbook, configuration, troubleshooting
- [ ] Monitoring/logging configured
- [ ] Secrets/API keys secured (not in git, using env vars or secrets manager)
- [ ] Documentation accessible to operations team

---

**Questions?** Start with README.md, then check the documentation guides in each project folder.
