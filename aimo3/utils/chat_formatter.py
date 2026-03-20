"""
Chat message formatting utilities.
"""

def format_messages(system_prompt, user_message):
    """Format messages for OpenAI chat completion."""
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_message}
    ]

def format_conversation(history, new_message):
    """Add new message to conversation history."""
    history.append({"role": "user", "content": new_message})
    return history