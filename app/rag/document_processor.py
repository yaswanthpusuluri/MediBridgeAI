from .chromadb_client import get_collection, embeddings_model

def add_document(collection_name: str, doc_id: str, text: str, metadata: dict = None):
    collection = get_collection(collection_name)
    embedding = embeddings_model.embed_query(text)
    collection.add(
        ids=[doc_id],
        embeddings=[embedding],
        documents=[text],
        metadatas=[metadata or {}]
    )

def query_documents(collection_name: str, query: str, n_results: int = 3):
    collection = get_collection(collection_name)
    query_embedding = embeddings_model.embed_query(query)
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )
    return results
