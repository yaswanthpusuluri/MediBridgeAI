import chromadb
from langchain_huggingface import HuggingFaceEmbeddings

chroma_client = chromadb.PersistentClient(path="./chroma_db")

embeddings_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def get_collection(collection_name: str):
    return chroma_client.get_or_create_collection(name=collection_name)
