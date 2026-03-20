"""
System prompt for AIMO3 baseline model.
"""

SYSTEM_PROMPT = """
You are a mathematical reasoning assistant. Solve the given problem step by step, showing all your work. Provide the final answer in the format: \\boxed{answer}
"""

def get_system_prompt():
    return SYSTEM_PROMPT