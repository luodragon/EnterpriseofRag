from collections import defaultdict

memory_store = defaultdict(list)

def save_message(
    session_id,
    role,
    content
):

    memory_store[
        session_id
    ].append({
        "role":role,
        "content":content
    })

def get_history(
    session_id
):

    return memory_store[
        session_id
    ][-10:]