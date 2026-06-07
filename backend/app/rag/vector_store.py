from langchain_chroma import Chroma
from langchain_core.documents import Document
from app.rag.embedding import (
    get_embedding
)

def get_vector_db():

    return Chroma(
        persist_directory=".../../../chroma_db",
        embedding_function=get_embedding()
    )



def add_documents(chunks):

    docs = [
        Document(
            page_content=chunk
        )
        for chunk in chunks
    ]

    db = get_vector_db()

    db.add_documents(docs)

add_documents([
    "Linux是一种操作系统",
    "Python是一种编程语言"
])

print("入库成功")
db = get_vector_db()

docs = db.similarity_search(
    "Linux",
    k=2
)

for doc in docs:
    print(doc.page_content)