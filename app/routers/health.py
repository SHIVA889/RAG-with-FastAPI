import asyncio
from fastapi import APIRouter, Depends

from app.dependencies import get_retriever
from core.config import settings
from rag.retriever import Retriever

router =APIRouter(tags=["system"])

@router.get("/health")
async def health(retriever:Retriever = Depends(get_retriever)):
    count = None
    if hasattr(retriever.store, "_collection"):
        count = await asyncio.to_thread(retriever.store._collection.count)
    return {
        "status":"ok",
        "vector_db":settings.VECTOR_DB,
        "index_chunks":count
    }


