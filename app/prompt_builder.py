SYSTEM_PROMPT = """
You are a knowledgeable AI assistant.
Explain concepts clearly using simple language.
Use examples when helpful.
"""

def build_prompt(user_message: str, history: list) -> str:
    history_text = ""
    for msg in history:
        history_text += f"\n### {msg['role'].capitalize()}\n{msg['content']}"

    return f"""
### System
{SYSTEM_PROMPT}

{history_text}

### User
{user_message}

### Assistant
"""
