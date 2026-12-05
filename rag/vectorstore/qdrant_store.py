from langchain_qdrant import QdrantVectorStore
from core.config import settings
from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance,VectorParams


def build_qdrant_store(embeddings , documents=None):
    client = QdrantClient(url=settings.QDRANT_URL, check_compatibility=True)
    if not client.collection_exists(collection_name=settings.QDRANT_COLLECTION):
        vector_size = len(embeddings.embed_query("text"))
        client.create_collection(
            collection_name=settings.QDRANT_COLLECTION,
            vectors_config=VectorParams(
                size=vector_size, distance = Distance.COSINE
            )
        )

    store = QdrantVectorStore(
        client=client,
        collection_name=settings.QDRANT_COLLECTION,
        embedding=embeddings
    )

    if documents:
        store.add_documents(documents)
    return store

   