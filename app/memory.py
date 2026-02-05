from collections import defaultdict
from typing import List, Dict

MAX_HISTORY = 6  # user+assistant pairs

# session_id -> list of messages
conversation_store: Dict[str, List[Dict]] = defaultdict(list)

def add_message(session_id: str, role: str, content: str):
    conversation_store[session_id].append({
        "role": role,
        "content": content
    })

    # Trim old messages
    if len(conversation_store[session_id]) > MAX_HISTORY * 2:
        conversation_store[session_id] = conversation_store[session_id][-MAX_HISTORY * 2:]


def get_history(session_id: str) -> List[Dict]:
    return conversation_store.get(session_id, [])
