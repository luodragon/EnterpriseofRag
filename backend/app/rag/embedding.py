from langchain_huggingface import HuggingFaceEmbeddings

def get_embedding():

    return HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-zh-v1.5",
        model_kwargs={
            "device": "cpu"
        }
    )

embedding = get_embedding()

vector = embedding.embed_query(
    "什么是Linux"
)

print(type(vector))
print(len(vector))
print(vector[:10])