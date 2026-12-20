from core.config import settings
from rag.embeddings import get_embeddings
from rag.vectorstore.factory import build_vector_store

class Retriever:

    # Singleton / Dependency injection pattern
    def __init__(self):
        self.store = build_vector_store(get_embeddings())

    def retrieve(self, question):
        return self.store.similarity_search(question, k = settings.TOP_K)

# retriever = Retriever()




