#!/usr/bin/env python3
"""
Validate the environment setup for AIMO3 project.
Checks for required packages and environment variables.
"""

import sys
import importlib
import os
from dotenv import load_dotenv

load_dotenv()

REQUIRED_PACKAGES = [
    'openai', 'transformers', 'torch', 'pandas', 'numpy',
    'sklearn', 'jupyter', 'matplotlib', 'requests'
]

REQUIRED_ENV_VARS = ['OPENAI_API_KEY']

def check_packages():
    """Check if required packages are installed."""
    missing = []
    for package in REQUIRED_PACKAGES:
        try:
            importlib.import_module(package)
            print(f"✓ {package} is installed")
        except ImportError:
            missing.append(package)
            print(f"✗ {package} is missing")

    return missing

def check_env_vars():
    """Check if required environment variables are set."""
    missing = []
    for var in REQUIRED_ENV_VARS:
        if os.getenv(var):
            print(f"✓ {var} is set")
        else:
            missing.append(var)
            print(f"✗ {var} is not set")

    return missing

def main():
    print("Validating AIMO3 environment...\n")

    print("Checking packages:")
    missing_packages = check_packages()

    print("\nChecking environment variables:")
    missing_vars = check_env_vars()

    if missing_packages or missing_vars:
        print("\n❌ Environment validation failed.")
        if missing_packages:
            print(f"Missing packages: {', '.join(missing_packages)}")
        if missing_vars:
            print(f"Missing env vars: {', '.join(missing_vars)}")
        sys.exit(1)
    else:
        print("\n✅ Environment is ready!")

if __name__ == "__main__":
    main()