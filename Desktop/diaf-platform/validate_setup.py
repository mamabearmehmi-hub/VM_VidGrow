#!/usr/bin/env python3
"""
DIAF Platform Setup Validator

Checks that installation is complete and functional.
Run after ./install.sh to verify everything is working.

Usage:
    python validate_setup.py
    python validate_setup.py --verbose
"""

import sys
import os
import json
import subprocess
from pathlib import Path
from typing import Tuple, List

# Color codes for terminal output
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"
BOLD = "\033[1m"


class ValidationResult:
    """Store validation check results."""

    def __init__(self):
        self.checks: List[Tuple[str, bool, str]] = []
        self.warnings: List[str] = []

    def add(self, name: str, passed: bool, details: str = ""):
        self.checks.append((name, passed, details))

    def warn(self, msg: str):
        self.warnings.append(msg)

    def summary(self) -> Tuple[int, int]:
        """Return (passed, total)."""
        passed = sum(1 for _, p, _ in self.checks if p)
        return passed, len(self.checks)

    def print_report(self):
        """Print validation report."""
        print("\n" + "=" * 60)
        print(f"{BOLD}DIAF Platform Setup Validation{RESET}")
        print("=" * 60)

        for name, passed, details in self.checks:
            status = f"{GREEN}✓{RESET}" if passed else f"{RED}✗{RESET}"
            detail_str = f" — {details}" if details else ""
            print(f"{status} {name}{detail_str}")

        if self.warnings:
            print(f"\n{YELLOW}Warnings:{RESET}")
            for warn in self.warnings:
                print(f"  ⚠️  {warn}")

        passed, total = self.summary()
        print("\n" + "-" * 60)

        if passed == total:
            print(f"{GREEN}{BOLD}✓ All checks passed!{RESET}")
            print(f"\nNext steps:")
            print(f"  1. Configure API key: nano compliance-audit-client/.env")
            print(f"  2. Run demo: cd compliance-audit-client && ./run_demo.sh")
            print(f"  3. Or start web UI: streamlit run compliance-audit-client/src/compliance_audit/ui/streamlit_app.py")
        else:
            print(f"{RED}{BOLD}✗ {total - passed} check(s) failed{RESET}")
            print(f"\nReview errors above and try again.")
            sys.exit(1)

        print("=" * 60 + "\n")


def check_python_version() -> bool:
    """Check Python 3.11+."""
    version = sys.version_info
    if version.major == 3 and version.minor >= 11:
        return True
    return False


def check_venv_active() -> bool:
    """Check if running in virtual environment."""
    return hasattr(sys, "real_prefix") or (
        hasattr(sys, "base_prefix") and sys.base_prefix != sys.prefix
    )


def check_file_exists(path: str) -> bool:
    """Check if file/directory exists."""
    return Path(path).exists()


def check_package_installed(package_name: str) -> bool:
    """Check if Python package is installed."""
    try:
        __import__(package_name)
        return True
    except ImportError:
        return False


def check_command_exists(cmd: str) -> bool:
    """Check if command exists in PATH."""
    result = subprocess.run(
        ["which", cmd], capture_output=True, text=True, timeout=5
    )
    return result.returncode == 0


def check_env_file() -> Tuple[bool, str]:
    """Check .env file and API key."""
    env_path = "compliance-audit-client/.env"

    if not Path(env_path).exists():
        return False, "Not found"

    # Load .env and check for API key
    try:
        from dotenv import load_dotenv

        load_dotenv(env_path)
        provider = os.getenv("LLM_PROVIDER")
        api_key = None

        if provider == "anthropic":
            api_key = os.getenv("ANTHROPIC_API_KEY")
            if not api_key or api_key == "your-api-key-here":
                return False, "ANTHROPIC_API_KEY not configured"
            if not api_key.startswith("sk-ant-"):
                return False, "ANTHROPIC_API_KEY format invalid"
        elif provider == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key or api_key == "your-api-key-here":
                return False, "OPENAI_API_KEY not configured"
            if not api_key.startswith("sk-"):
                return False, "OPENAI_API_KEY format invalid"
        else:
            return False, f"LLM_PROVIDER invalid: {provider}"

        return True, f"{provider.upper()} API key configured"

    except Exception as e:
        return False, f"Error reading .env: {str(e)}"


def check_tests_pass() -> Tuple[bool, str]:
    """Run core tests to verify functionality."""
    try:
        result = subprocess.run(
            ["pytest", "diaf-core/tests/unit", "-q", "--tb=no"],
            capture_output=True,
            text=True,
            timeout=30,
        )

        if "passed" in result.stdout:
            # Extract count
            lines = result.stdout.strip().split("\n")
            for line in lines:
                if "passed" in line:
                    return True, line.strip()
            return True, "Tests passed"

        return False, "Tests failed (run 'pytest diaf-core/tests -v' for details)"

    except subprocess.TimeoutExpired:
        return False, "Tests timed out"
    except Exception as e:
        return False, f"Could not run tests: {str(e)}"


def check_imports() -> Tuple[bool, List[str]]:
    """Check that key packages import correctly."""
    packages = [
        "diaf",
        "fastapi",
        "pydantic",
        "anthropic",
        "streamlit",
        "pytest",
    ]
    failed = []

    for pkg in packages:
        try:
            __import__(pkg)
        except ImportError:
            failed.append(pkg)

    return len(failed) == 0, failed


def run_validation(verbose: bool = False) -> ValidationResult:
    """Run all validation checks."""
    result = ValidationResult()

    # Python version
    if check_python_version():
        result.add(
            "Python version",
            True,
            f"{sys.version_info.major}.{sys.version_info.minor}",
        )
    else:
        result.add("Python version", False, "Requires Python 3.11+")

    # Virtual environment
    if check_venv_active():
        result.add("Virtual environment", True, "Active")
    else:
        result.warn("Not running in virtual environment (recommended: python -m venv .venv)")

    # Core files
    files_to_check = [
        ("diaf-core", "diaf-core/"),
        ("compliance-audit-client", "compliance-audit-client/"),
        ("README.md", "README.md"),
        ("install.sh", "install.sh"),
        ("DEPLOYMENT.md", "DEPLOYMENT.md"),
        ("CLIENT_ONBOARDING.md", "CLIENT_ONBOARDING.md"),
    ]

    for name, path in files_to_check:
        exists = check_file_exists(path)
        result.add(f"File/folder: {name}", exists, path if exists else "Not found")

    # Package imports
    imports_ok, failed_imports = check_imports()
    if imports_ok:
        result.add("Package imports", True, "All required packages available")
    else:
        result.add("Package imports", False, f"Missing: {', '.join(failed_imports)}")

    # Environment file
    env_ok, env_detail = check_env_file()
    result.add(".env configuration", env_ok, env_detail)

    # Tests
    tests_ok, test_detail = check_tests_pass()
    result.add("Unit tests", tests_ok, test_detail)

    return result


def main():
    verbose = "--verbose" in sys.argv

    print(f"\n{BLUE}Validating DIAF Platform setup...{RESET}\n")

    result = run_validation(verbose=verbose)
    result.print_report()


if __name__ == "__main__":
    main()
