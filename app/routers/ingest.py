# ==============  this file helps to ingest and upload documents ===============


import asyncio
from pathlib import Path
from fastapi import APIRouter, BackgroundTasks, File, UploadFile, status

from app.schemas.ingest import IngestRequest, IngestResponse, UploadResponse
from core.exceptions import IngestionError, UnsupportedFileError
from core.logging import get_logger
from rag.ingestion import ingest_directory 
from rag.loader import SUPPORTED

router = APIRouter(tags=["Ingestion"])
logger = get_logger(__name__)
DOCS_DIR = Path("data/documents")

@router.post("/ingest", response_model=IngestResponse)
async def ingest(payload : IngestRequest, background_task:BackgroundTasks):
    if payload.run_in_background:
        background_task.add_task(ingest_directory, payload.directory)
        return IngestResponse(
            status="accepted",
            message=f"Ingestion started for {payload.directory}"
        )
    try:
        result = await asyncio.to_thread(ingest_directory, payload.directory)
    except ValueError as exc:
        raise IngestionError(str(exc)) from exc
    
    logger.info("Ingestion finished : %s", result)
    return IngestResponse(
        status="completed",
        docs=result["Docs"],
        chunks=result["chunks"],
        vector_store= result["vector_store"],
    )

@router.post("/upload", response_model=UploadResponse, status_code=status.HTTP_201_CREATED)
async def upload_document(file:UploadFile = File(...), auto_ingest :bool = True):
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in SUPPORTED:
        raise UnsupportedFileError(             
            f"unsupported file . allowed {sorted(SUPPORTED)}"
        ) 
        
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    target_path = DOCS_DIR / Path(file.filename).name
    content = await file.read()
    await asyncio.to_thread(target_path.write_bytes, content)

    ingestion_result = None
    if auto_ingest:
        ingestion_result = await asyncio.to_thread(ingest_directory, str(DOCS_DIR))

    return UploadResponse(
        filename=target_path.name,
        bytes=len(content),
        ingestion=ingestion_result,
    )   
    