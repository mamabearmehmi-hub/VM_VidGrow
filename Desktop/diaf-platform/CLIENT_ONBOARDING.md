# Client Onboarding Guide

Step-by-step process for integrating DIAF Platform into your workflow.

## Phase 1: Setup (30 min)

### Step 1.1 – Clone & Install
```bash
git clone <your-repo> diaf-platform
cd diaf-platform
./install.sh
```

**What happens:**
- Checks Python 3.11+
- Creates virtual environment
- Installs diaf-core and compliance-audit-client
- Creates `.env` template
- Runs validation tests

**Outcome:** ✓ All green in test summary

---

### Step 1.2 – Configure API Key
Edit `compliance-audit-client/.env`:

```bash
nano compliance-audit-client/.env
```

Set your API key (Anthropic or OpenAI):
```bash
LLM_PROVIDER=anthropic
ANTHROPIC_API_KEY=sk-ant-...
```

Save and exit.

**Verify:**
```bash
python -c "import os; from dotenv import load_dotenv; \
load_dotenv('compliance-audit-client/.env'); \
print('✓ API key loaded' if os.getenv('ANTHROPIC_API_KEY') else '✗ Not found')"
```

---

### Step 1.3 – Test with Demo Data
```bash
cd compliance-audit-client
./run_demo.sh
```

**What you'll see:**
```
━━━ Processing sample documents ━━━
✓ driver_license.txt → Classification: compliance_doc (confidence: 0.98)
✓ proof_of_address.txt → Classification: compliance_doc (confidence: 0.95)
✓ background_check.txt → Classification: unknown (graceful fallback)
✓ insurance.txt → Classification: compliance_doc (confidence: 0.88)

━━━ Validation Results ━━━
Checks passed: 4/4
Risk score: 0.12 (APPROVE)

━━━ Summary ━━━
"Four compliance documents were processed..."
```

**What this proves:**
- ✓ API connection working
- ✓ Document classification functional
- ✓ Extraction & confidence scoring working
- ✓ Validation rules applied
- ✓ Risk scoring deterministic (not mocked)

---

## Phase 2: Web Interface (10 min)

### Step 2.1 – Start Dashboard
```bash
cd compliance-audit-client
streamlit run src/compliance_audit/ui/streamlit_app.py
```

**Opens:** http://localhost:8501

---

### Step 2.2 – Upload Your Documents
1. Click **"Upload Documents"** tab
2. Drag in PDF or TXT files
3. Or paste raw text in **"Paste Text"** tab
4. Click **"Audit"** button

---

### Step 2.3 – Review Results
Dashboard shows:
- **Classification**: Document type + confidence
- **Extracted Fields**: Company name, date, amount, currency (with confidence intervals)
- **Validation**: Cross-document checks (amounts match? dates align?)
- **Risk Score**: 0.0–1.0 (higher = riskier)
- **Recommendation**: Approve / Review / Reject
- **Summary**: AI-generated overview

---

## Phase 3: Customize Rules (20 min)

### Step 3.1 – Review Default Rules
Open `compliance-audit-client/config/compliance-rules.yaml`:

```yaml
validation:
  amount_tolerance_pence: 1      # ±£0.01
  company_similarity_threshold: 0.8  # 80% fuzzy match
  date_tolerance_days: 7         # ±7 days
  
risk_scoring:
  thresholds:
    approve: 0.15
    review: 0.6
```

These are **fully auditable, deterministic rules** — no black-box ML.

---

### Step 3.2 – Adjust for Your Workflow
Edit the file:

**Example: Stricter compliance (financial services)**
```yaml
validation:
  amount_tolerance_pence: 0      # Exact match only
  company_similarity_threshold: 0.95  # 95% match
  date_tolerance_days: 1         # ±1 day only
  
risk_scoring:
  thresholds:
    approve: 0.05    # Very conservative
    review: 0.2
```

**Example: Looser compliance (research/demo)**
```yaml
validation:
  amount_tolerance_pence: 100    # ±£1.00
  company_similarity_threshold: 0.6  # 60% match
  date_tolerance_days: 30        # ±30 days
```

---

### Step 3.3 – Test Changes
1. Edit `config/compliance-rules.yaml`
2. Re-run demo: `./run_demo.sh`
3. Verify risk scores changed as expected

**Example:**
- Default config: Risk = 0.12 (APPROVE)
- Stricter config: Risk = 0.35 (REVIEW)
- Looser config: Risk = 0.05 (APPROVE)

---

## Phase 4: CLI Usage (Advanced)

### Step 4.1 – Batch Processing
```bash
# Audit documents in a folder
compliance-audit --folder ./my-documents

# With custom config
compliance-audit --folder ./my-documents --config ./my-rules.yaml

# Verbose output (see per-rule scoring)
compliance-audit --folder ./my-documents --verbose
```

---

### Step 4.2 – Export to File
```bash
# Save results as JSON
compliance-audit --folder ./my-documents --output results.json

# Results include:
# - Extracted fields per document
# - Validation issues found
# - Risk score + rationale
# - Recommended action
```

---

## Phase 5: Integration (Your Workflow)

### Option A: Embedded API (Python)

```python
import asyncio
from diaf import process_documents, recommend_action

async def audit_documents():
    result = await process_documents(
        files=['invoice.pdf', 'receipt.pdf'],
        document_types=['invoice', 'receipt'],
        llm_provider='anthropic'
    )
    
    # Returns: ProcessingResult
    # - result.documents[0].extracted → company_name, date, total_amount, currency
    # - result.documents[0].confidence → per-field confidence
    # - result.validation.issues → list of problems found
    # - result.risk_score → 0.0–1.0
    
    action = recommend_action(result.risk_score)
    # action = 'approve' | 'review' | 'reject'
    
    return result

# Use it
result = asyncio.run(audit_documents())
print(f"Action: {recommend_action(result.risk_score)}")
```

---

### Option B: REST API (Webhook/Service)

Spin up FastAPI endpoint:

```bash
# In diaf-core, there's an example FastAPI app:
# See: diaf-core/src/diaf/app/main.py

# For your deployment:
# 1. Copy example app
# 2. Host on your server
# 3. POST /process with documents
# 4. Get JSON response with extracted data + risk score
```

**Example request:**
```bash
curl -X POST http://localhost:8000/process \
  -F "files=@invoice.pdf" \
  -F "files=@receipt.pdf"
```

**Response:**
```json
{
  "documents": [
    {
      "id": "doc_1",
      "type": "invoice",
      "extracted": {
        "company_name": {"value": "Acme Corp", "confidence": 0.95},
        "total_amount": {"value": 1500.0, "confidence": 0.98}
      }
    }
  ],
  "validation": {
    "issues": [],
    "passed": true
  },
  "risk_score": 0.12,
  "action": "approve"
}
```

---

### Option C: Google Drive Integration (Production)

**Setup:**
1. Create Google service account (see [DEPLOYMENT.md](./DEPLOYMENT.md))
2. Share Google Drive folder with service account
3. Update `.env` with folder ID

**Usage:**
```bash
# Automatically reads from Drive folder
compliance-audit --drive

# Results append to Google Sheet
# (configure GOOGLE_SHEETS_ID in .env)
```

---

## Phase 6: Team Training

### For End Users
- **Dashboard walk-through:** [training video script or doc]
- **Sample documents:** `compliance-audit-client/demo/sample_client_folder/`
- **Common workflows:**
  - Upload documents → View extraction → Review validation issues → Export results
  - Use decision (approve/review/reject) to route documents

### For Developers
- **Architecture:** [`diaf-core/docs/ARCHITECTURE.md`](./diaf-core/docs/ARCHITECTURE.md) — understand 60/30/10 principle
- **Extending:** [`diaf-core/docs/EXTENDING.md`](./diaf-core/docs/EXTENDING.md) — add custom rules, document types, plugins
- **API:** Use embedded API (Python) or REST endpoint to integrate into workflows

### For Operations
- **Runbook:** [`compliance-audit-client/docs/RUNBOOK.md`](./compliance-audit-client/docs/RUNBOOK.md) — daily operations, troubleshooting
- **Monitoring:** Check logs, verify API key rotation quarterly
- **Backups:** Store rule configs in version control

---

## Validation Checklist

Before going live:

- [ ] Demo runs successfully: `./run_demo.sh` → all green
- [ ] Dashboard loads at http://localhost:8501
- [ ] Custom rules file created and tested
- [ ] Risk thresholds match your audit policy
- [ ] Team walked through dashboard
- [ ] Developers understand plugin system
- [ ] Ops team knows how to update rules, debug issues
- [ ] API key secured (not committed to git)
- [ ] Monitoring/logging configured (if using cloud deployment)

---

## Support & Troubleshooting

### "Demo fails with API error"
```bash
# 1. Verify API key is set
grep ANTHROPIC_API_KEY compliance-audit-client/.env

# 2. Test API connection
python -c "from anthropic import Anthropic; \
c = Anthropic(api_key='sk-ant-...'); \
print('✓ API working')"
```

### "Documents not classifying correctly"
1. Check document has relevant keywords (invoice, receipt, contract, etc.)
2. Review `diaf-core/src/diaf/agents/classifier.py` for keyword list
3. Lower classification threshold (see [Phase 3](#phase-3-customize-rules-20-min))

### "Confidence scores seem wrong"
- Review two-layer scoring: LLM confidence + format validation
- Check `diaf-core/tests/test_confidence.py` for scoring examples
- All scores are auditable — see code, not black-box

### "How do I add a new document type?"
- See [`diaf-core/docs/EXTENDING.md`](./diaf-core/docs/EXTENDING.md)
- Add Pydantic schema + extraction prompt + classifier keywords
- Takes ~10 min per document type

---

## Next Steps

1. **Immediate:** Run Phase 1–2 (Setup & Dashboard) — 40 min
2. **This week:** Complete Phase 3–4 (Customize rules, CLI) — 1 hour
3. **This month:** Integrate into workflow (Phase 5) — depends on your use case
4. **Ongoing:** Team training, rule refinement, monitoring

---

**Questions?** Check README.md, DEPLOYMENT.md, or the docs in each project folder.

Your setup is self-contained — you own the infrastructure, the rules, the AI subscription. No vendor lock-in.
