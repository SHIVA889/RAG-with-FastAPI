from rag.chunker import splite_docs
from  rag.loader import  laod_document
from rag.embeddings import get_embeddings
from rag.vectorstore.factory import build_vector_store

def ingest_directory(directory="data/documents"):
    docs = laod_document(directory)
    if not docs:
        raise ValueError(f"No suport document found in {directory}")
    chunks = splite_docs(docs)
    embeddings = get_embeddings()
    store = build_vector_store(embeddings, chunks)
    return {"Docs": len(docs), "chunks":len(chunks), "vector_store":store.__class__.__name__}

if __name__ == "__main__":
    result = ingest_directory()
    print(result)
    