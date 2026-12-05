from pydantic import BaseModel, Field
from core.config import settings


# asking question 
class QueryRequest(BaseModel):
    question:str = Field(..., min_length=2, examples=["what is the notice period ?"])
    top_k:int =Field(default=settings.TOP_K, ge=1, le=20)

# retrieve only chunks
class ChunkResponse(BaseModel):
    content:str
    source :str | None = None
    start_index :int | None= None

# for /retreive endpoint
class RetrieveRespone(BaseModel):
    question:str
    result :list[ChunkResponse]

# for /ask endpoint
class AskResponse(BaseModel):
    question:str
    answer:str
    source:list[ChunkResponse]


