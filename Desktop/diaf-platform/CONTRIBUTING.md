# Contributing to DIAF Platform

Guide for developers extending or modifying the platform.

## Architecture Overview

**60/30/10 Principle:**
- **60% Infrastructure** — ingestion, schemas, API, async pipeline
- **30% Rules** — classifier keywords, validator thresholds, scorer logic
- **10% AI** — Claude extraction, classification fallback, summary

This keeps the system auditable, transparent, and controllable.

## Project Structure

```
diaf-platform/
├── diaf-core/                    # Reusable library
│   ├── src/diaf/
│   │   ├── agents/               # Classifier, extractor, summariser
│   │   ├── engine/               # Validator, scorer
│   │   ├── services/             # LLM client (OpenAI/Anthropic)
│   │   ├── schemas/              # Pydantic models
│   │   ├── plugins/              # Base classes for extensibility
│   │   └── orchestration/        # Main pipeline
│   ├── tests/                    # Unit tests
│   └── docs/
│       ├── ARCHITECTURE.md       # Design deep-dive
│       └── EXTENDING.md          # How to add features
│
├── compliance-audit-client/      # Reference implementation
│   ├── src/compliance_audit/
│   │   ├── integrations/         # Drive, Sheets, local plugins
│   │   ├── compliance/           # Compliance rules engine
│   │   ├── ui/                   # Streamlit dashboard
│   │   └── main.py              # CLI orchestration
│   ├── config/                   # YAML rules
│   ├── demo/                     # Sample documents
│   └── docs/
│       ├── SETUP.md
│       ├── RUNBOOK.md
│       ├── TRAINING.md
│       └── DEPLOYMENT.md
│
├── README.md                     # Platform overview
├── QUICK_START.md               # 5-minute setup
├── CLIENT_ONBOARDING.md         # Step-by-step client guide
├── DEPLOYMENT.md                # Deployment scenarios
├── CONTRIBUTING.md              # This file
└── install.sh                   # Unified setup script
```

## Development Workflow

### 1. Fork & Clone
```bash
git clone <your-fork>
cd diaf-platform
git checkout -b feature/my-feature
```

### 2. Install in Editable Mode
```bash
./install.sh
# Then make changes to source files (auto-reloaded in editable mode)
```

### 3. Write Tests First (TDD)
```bash
# Unit test (no API key needed)
pytest diaf-core/tests/unit/test_my_feature.py -v

# Integration test (requires API key)
pytest diaf-core/tests/integration/test_my_feature.py -v
```

### 4. Run Existing Tests
```bash
pytest diaf-core/tests -v
pytest compliance-audit-client/tests -v
```

### 5. Validate with Demo
```bash
./compliance-audit-client/run_demo.sh
# All checks should pass with your changes
```

### 6. Format & Lint
```bash
# Format code (optional but recommended)
black diaf-core/src compliance-audit-client/src

# Check imports
isort diaf-core/src compliance-audit-client/src

# Type checking (optional)
mypy diaf-core/src --ignore-missing-imports
```

### 7. Commit & Push
```bash
git add .
git commit -m "Add feature: description of what changed"
git push origin feature/my-feature
```

### 8. Create Pull Request
- Title: "Add feature: X" or "Fix bug: Y"
- Description: What changed and why
- Test evidence: Screenshot or output showing it works
- Link to relevant docs (ARCHITECTURE.md, EXTENDING.md)

---

## Common Tasks

### Add a New Document Type

**Example: Adding "PO (Purchase Order)" classification**

**1. Add schema** (`diaf-core/src/diaf/schemas/financial.py`):
```python
from pydantic import BaseModel, Field

class PurchaseOrder(BaseModel):
    """Purchase order schema."""
    po_number: str = Field(..., description="PO identifier")
    vendor_name: str = Field(..., description="Supplier company")
    order_date: str
    delivery_date: str
    total_amount: float
    currency: str
    line_items: int  # Number of items
```

**2. Update classifier keywords** (`diaf-core/src/diaf/agents/classifier.py`):
```python
CLASSIFICATION_RULES = {
    'purchase_order': [
        'PO', 'purchase order', 'vendor', 'po number',
        'delivery date', 'line items'
    ],
    # ... existing rules
}
```

**3. Add extraction prompt** (`diaf-core/src/diaf/agents/extractor.py`):
```python
EXTRACTION_PROMPTS = {
    'purchase_order': """
    Extract from Purchase Order:
    - PO number
    - Vendor name
    - Order date (DD MMM YYYY)
    - Delivery date
    - Total amount (numeric, e.g., 1500.00)
    - Currency (ISO code, e.g., GBP)
    - Count of line items
    """,
    # ... existing prompts
}
```

**4. Add validation rule** (`diaf-core/src/diaf/engine/validator.py`):
```python
def validate_po_dates(docs: List[ExtractedDocument]) -> List[ValidationIssue]:
    """Check PO delivery date is after order date."""
    issues = []
    for doc in docs:
        if doc.type != 'purchase_order':
            continue
        order_date = parse_date(doc.extracted['order_date'].value)
        delivery_date = parse_date(doc.extracted['delivery_date'].value)
        if delivery_date < order_date:
            issues.append(ValidationIssue(
                type='delivery_before_order',
                severity='high',
                documents=[doc.id]
            ))
    return issues
```

**5. Update scoring** (`diaf-core/src/diaf/engine/scorer.py`):
```python
def score_po(doc: ExtractedDocument, issues: List[ValidationIssue]) -> float:
    """Risk score for PO."""
    score = 0.0
    
    # Penalize low confidence fields
    if doc.extracted['po_number'].confidence < 0.80:
        score += 0.2
    
    # Penalize validation issues
    if any(i.type == 'delivery_before_order' for i in issues):
        score += 0.5
    
    return min(score, 1.0)
```

**6. Test** (`diaf-core/tests/unit/test_po.py`):
```python
def test_po_extraction():
    po_text = "PO: 12345\nVendor: Acme Corp\nOrder: 15 Mar 2025..."
    doc = extract_document(po_text, document_type='purchase_order')
    assert doc.extracted['po_number'].value == '12345'
    assert doc.extracted['po_number'].confidence > 0.8
```

**7. Run demo to verify:**
```bash
./compliance-audit-client/run_demo.sh
# Should classify POs correctly
```

---

### Add a Custom Validation Rule

**Example: Enforce minimum order value**

In `diaf-core/src/diaf/engine/validator.py`:
```python
class MinimumAmountRule:
    """Ensure amounts exceed minimum threshold."""
    
    def __init__(self, min_pence: int = 5000):  # £50
        self.min_pence = min_pence
    
    def validate(self, docs: List[ExtractedDocument]) -> List[ValidationIssue]:
        issues = []
        for doc in docs:
            if doc.type not in ['invoice', 'receipt', 'po']:
                continue
            
            amount = doc.extracted['total_amount'].value
            if amount * 100 < self.min_pence:
                issues.append(ValidationIssue(
                    type='below_minimum_amount',
                    severity='medium',
                    documents=[doc.id],
                    description=f"Amount {amount} below £{self.min_pence/100}"
                ))
        
        return issues
```

Then add to pipeline:
```python
# In pipeline.py
validators = [
    AmountMatchValidator(),
    CompanyMatchValidator(),
    DateMatchValidator(),
    MinimumAmountRule(min_pence=5000),  # Add this
]
```

---

### Add a Custom Output Plugin

**Example: Export to Slack**

Create `compliance-audit-client/src/compliance_audit/integrations/slack.py`:
```python
from diaf.plugins import BaseOutputPlugin
from diaf.schemas import ProcessingResult
import requests

class SlackPlugin(BaseOutputPlugin):
    """Export audit results to Slack channel."""
    
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url
    
    def export(self, result: ProcessingResult, path: str = None):
        """Send results to Slack."""
        message = f"""
*Audit Results*
Documents: {len(result.documents)}
Risk Score: {result.risk_score:.2f}
Action: {recommend_action(result.risk_score)}
Issues: {len(result.validation.issues)}
"""
        requests.post(self.webhook_url, json={'text': message})
```

Use in your client:
```python
from compliance_audit.integrations.slack import SlackPlugin

result = await process_documents(...)
slack = SlackPlugin(webhook_url='https://hooks.slack.com/...')
slack.export(result)
```

---

## Testing Guidelines

### Unit Tests (No API Key)
Fast, isolated tests for individual functions:
```bash
pytest diaf-core/tests/unit -v
```

### Integration Tests (Requires API Key)
Full end-to-end tests with real LLM:
```bash
pytest diaf-core/tests/integration -v
```

### Coverage
```bash
pytest diaf-core/tests --cov=diaf --cov-report=html
# Opens htmlcov/index.html
```

---

## Code Quality Standards

1. **Type hints** — All functions should have type annotations
2. **Docstrings** — All modules/classes/functions documented
3. **Tests** — Feature not complete without tests
4. **No breaking changes** — API additions must be backward compatible
5. **Deterministic** — No randomness in rules/validation (only in sampling for demos)

---

## Documentation Updates

When you add a feature:

1. Update **ARCHITECTURE.md** if design changed
2. Update **EXTENDING.md** if adding extension point
3. Add docstring to code
4. Add test example to demonstrate usage
5. Update this file if workflow changed

---

## Questions?

- Check existing tests: `diaf-core/tests/`
- Review ARCHITECTURE.md for design principles
- Look at compliance-audit-client as example of extending diaf-core
- Open an issue if something is unclear

---

## Pull Request Checklist

Before submitting PR:

- [ ] Tests pass: `pytest diaf-core/tests compliance-audit-client/tests -v`
- [ ] Demo works: `./compliance-audit-client/run_demo.sh`
- [ ] No API keys in code or diffs
- [ ] Type hints added to new functions
- [ ] Docstrings added
- [ ] Commit messages are clear and specific
- [ ] Documentation updated (ARCHITECTURE.md, EXTENDING.md, etc.)
- [ ] Changes backward compatible (or major version bump planned)

---

**Thank you for contributing!**
