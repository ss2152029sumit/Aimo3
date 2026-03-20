"""
Tree of Thoughts iterative reasoning loop.
"""

from openai import OpenAI
import os
from utils.chat_formatter import format_messages
from utils.constants import DEFAULT_MODEL, MAX_TOKENS

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def tir_reasoning(problem, max_iterations=3):
    """Perform iterative reasoning on a problem."""
    messages = format_messages("You are a math expert. Think step by step.", problem)

    for i in range(max_iterations):
        response = client.chat.completions.create(
            model=DEFAULT_MODEL,
            messages=messages,
            max_tokens=MAX_TOKENS
        )
        answer = response.choices[0].message.content
        messages.append({"role": "assistant", "content": answer})

        # Check if answer is complete
        if "\\boxed{" in answer:
            break

        # Add reflection prompt
        messages.append({"role": "user", "content": "Is this correct? Continue reasoning."})

    return answer