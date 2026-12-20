from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    API_KEY:str =""
    EMBEDDING_MODEL:str = "sentence-transformers/all-MiniLM-L6-v2"
    LLM_MODEL:str = "gemini-3.5-flash-lite"
    EMBEDDING_DEVICE:str="cpu"
    CHUNK_SIZE:int = 1000
    CHUNK_OVERLAP:int = 100
    TOP_K:int = 4
    CHROMA_PERSISTENT_DIRECTORY:str = "./storage/chroma"
    QDRANT_COLLECTION:str = "customer_support_knowledge"
    QDRANT_URL:str = "http://localhost:6333"
    VECTOR_DB:str= "chromadb"

    model_config = SettingsConfigDict(env_file =".env", extra="ignore")

settings = Settings()

