from rag.vectorstore.chroma_store import build_chroma_store
from rag.vectorstore.qdrant_store import build_qdrant_store
from core.config import settings

def build_vector_store(embeddings, documents=None):
    backend = settings.VECTOR_DB.lower()
    if backend == "chromadb":
        return build_chroma_store(embeddings, documents)
    if backend == "qdrant":
        return build_qdrant_store(embeddings, documents)
    
    raise ValueError(f"Unsupported vectordb {backend} choose  qdrant or chromadb ")
