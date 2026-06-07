from app.rag.retriever import retrieve
from app.rag.prompt import build_prompt

from app.llm.deepseek import chat


def rag_chat(question):

    docs = retrieve(question)

    prompt = build_prompt(
        question,
        docs
    )

    answer = chat([
        {
            "role": "user",
            "content": prompt
        }
    ])

    return {
        "answer": answer,
        "docs": [
            doc.page_content[:200]
            for doc in docs
        ]
    }