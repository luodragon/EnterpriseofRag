from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from app.rag.vector_store import (
    get_vector_db
)
embedding = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-zh-v1.5"
)

db = Chroma(
    persist_directory="./vector_db/chroma_db",
    embedding_function=embedding
)

def search_docs(query):

    docs = db.similarity_search(
        query,
        k=3
    )

def retrieve(query, k=5):
    db = get_vector_db()

    docs = db.similarity_search(
        query,
        k=k
    )

    return docs