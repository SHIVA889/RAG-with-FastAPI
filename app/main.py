
# Main entry point

import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI
from langchain_google_genai import ChatGoogleGenerativeAI

from app.routers import health,ingest, rag
from core.config import settings
from core.exceptions import register_exception_handler
from core.logging import  get_logger, setup_logging
from rag.retriever import Retriever




setup_logging()
logger = get_logger(__name__)

@asynccontextmanager
async def lifespan(app:FastAPI):
    logger.info("initializing retriever and LLM .. ")
# Initializing the retriever and llm
    app.state.retriever = await asyncio.to_thread(Retriever)
    app.state.llm = ChatGoogleGenerativeAI(
        model = settings.LLM_MODEL,
        google_api_key = settings.API_KEY,
        temperature = 0.2
    )
    logger.info("Start up completed")
    yield
    logger.info("Shutting down api")

# Creating app 
app = FastAPI(
    title="RAG support API",
    version="1.0.0",
    lifespan=lifespan
)

register_exception_handler(app)
app.include_router(health.router)
app.include_router(ingest.router)
app.include_router(rag.router)


