#!/bin/bash
set -e

# DIAF Platform — Unified Installation Script
# Installs both diaf-core and compliance-audit-client with environment setup

PYTHON_VERSION="3.11"
VENV_DIR=".venv"
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "DIAF Platform Installation"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# 1. Check Python version
echo ""
echo "1. Checking Python version..."
if ! command -v python${PYTHON_VERSION} &> /dev/null; then
    echo "❌ Python ${PYTHON_VERSION} not found."
    echo "   Install from https://www.python.org or homebrew:"
    echo "   brew install python@${PYTHON_VERSION}"
    exit 1
fi

PYTHON_PATH=$(which python${PYTHON_VERSION})
echo "✓ Found Python at: $PYTHON_PATH"

# 2. Create virtual environment
echo ""
echo "2. Creating virtual environment..."
if [ -d "$VENV_DIR" ]; then
    echo "   Virtual environment already exists at $VENV_DIR"
    read -p "   Recreate? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -rf "$VENV_DIR"
        $PYTHON_PATH -m venv "$VENV_DIR"
        echo "✓ Virtual environment recreated"
    fi
else
    $PYTHON_PATH -m venv "$VENV_DIR"
    echo "✓ Virtual environment created at $VENV_DIR"
fi

# Activate venv
source "$VENV_DIR/bin/activate"
echo "✓ Virtual environment activated"

# 3. Upgrade pip and install build tools
echo ""
echo "3. Upgrading pip and installing build tools..."
pip install --upgrade pip setuptools wheel > /dev/null 2>&1
echo "✓ pip, setuptools, wheel upgraded"

# 4. Install diaf-core
echo ""
echo "4. Installing diaf-core..."
cd "$SCRIPT_DIR/diaf-core"
pip install -e . > /dev/null 2>&1
echo "✓ diaf-core installed"
cd "$SCRIPT_DIR"

# 5. Install compliance-audit-client
echo ""
echo "5. Installing compliance-audit-client..."
cd "$SCRIPT_DIR/compliance-audit-client"
pip install -e . > /dev/null 2>&1
echo "✓ compliance-audit-client installed"
cd "$SCRIPT_DIR"

# 6. Setup environment file
echo ""
echo "6. Configuring environment..."
ENV_FILE="compliance-audit-client/.env"

if [ ! -f "$ENV_FILE" ]; then
    echo "   Creating .env file..."
    cat > "$ENV_FILE" << 'ENVTEMPLATE'
# LLM Configuration
LLM_PROVIDER=anthropic
ANTHROPIC_API_KEY=your-api-key-here

# Or use OpenAI:
# LLM_PROVIDER=openai
# OPENAI_API_KEY=sk-...

# Model selection
LLM_MODEL=claude-haiku-4-5-20251001

# File size limit (MB)
MAX_FILE_SIZE_MB=10

# Google Drive (optional, for production)
# GOOGLE_SERVICE_ACCOUNT_JSON=/path/to/service-account.json
# GOOGLE_DRIVE_FOLDER_ID=your-folder-id
# GOOGLE_SHEETS_ID=your-sheet-id
ENVTEMPLATE
    echo "✓ .env created at $ENV_FILE"
    echo ""
    echo "   ⚠️  IMPORTANT: Edit .env and add your API key:"
    echo "      nano $ENV_FILE"
else
    echo "✓ .env already exists"
fi

# 7. Run validation tests
echo ""
echo "7. Running validation tests..."
cd "$SCRIPT_DIR/diaf-core"
if pytest tests/unit -q --tb=no 2>&1 | grep -q "passed"; then
    echo "✓ diaf-core tests passed"
else
    echo "⚠️  Some tests failed (run 'pytest diaf-core/tests -v' for details)"
fi
cd "$SCRIPT_DIR"

# 8. Summary
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✓ Installation Complete"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Next steps:"
echo ""
echo "1. Configure your API key:"
echo "   nano $ENV_FILE"
echo ""
echo "2. Run the demo:"
echo "   cd compliance-audit-client"
echo "   ./run_demo.sh"
echo ""
echo "3. Or start the web UI:"
echo "   streamlit run src/compliance_audit/ui/streamlit_app.py"
echo ""
echo "4. Or use the CLI:"
echo "   compliance-audit --help"
echo ""
echo "For more info: see README.md"
echo ""
