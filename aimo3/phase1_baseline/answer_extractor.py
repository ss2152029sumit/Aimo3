"""
Extract final answer from model response.
"""

import re

def extract_answer(response):
    """Extract the boxed answer from response."""
    match = re.search(r'\\boxed\{([^}]+)\}', response)
    if match:
        return match.group(1).strip()
    return None

def extract_all_answers(response):
    """Extract all boxed answers."""
    matches = re.findall(r'\\boxed\{([^}]+)\}', response)
    return [m.strip() for m in matches]