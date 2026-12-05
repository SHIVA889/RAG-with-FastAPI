from langchain_chroma import Chroma
from core.config import settings

COLLECTION_NAME = "customer_support_knowledge"

def build_chroma_store(embeddings, documents=None) -> Chroma:
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=settings.CHROMA_PERSISTENT_DIRECTORY,
    )

    if documents:
        vector_store.add_documents(documents)

    return vector_store

    