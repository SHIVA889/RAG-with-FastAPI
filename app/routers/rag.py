from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from app.dependencies import get_rag_service
from app.schemas.rag import AskResponse, QueryRequest, RetrieveRespone
from app.services.rag_services import RagServices

router = APIRouter(tags=["RAG"])

@router.post("/retriever", response_model= RetrieveRespone )
async def retrieve_chunks(
    payload:QueryRequest,
    service:RagServices = Depends(get_rag_service)
):
    return await service.retrieve(payload.question, payload.top_k)

@router.post("/ask", response_model=AskResponse)
async def ask_question(payload:QueryRequest, service:RagServices = Depends(get_rag_service)):
    return await service.ask(payload.question , payload.top_k)

@router.post("/ask/stream")
async def ask_question_stream(payload : QueryRequest, service :RagServices = Depends(get_rag_service)):
    return StreamingResponse(
        service.ask_stream(payload.question, payload.top_k),
        media_type="text/plain",
    )