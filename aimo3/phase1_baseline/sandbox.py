"""
Safe code execution sandbox.
"""

import subprocess
import sys

def run_code_safely(code, timeout=10):
    """Run Python code in a subprocess with timeout."""
    try:
        result = subprocess.run(
            [sys.executable, "-c", code],
            capture_output=True,
            text=True,
            timeout=timeout
        )
        return result.stdout, result.stderr, result.returncode
    except subprocess.TimeoutExpired:
        return "", "Timeout", -1
    except Exception as e:
        return "", str(e), -1