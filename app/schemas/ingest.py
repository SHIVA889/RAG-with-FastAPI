from pydantic import BaseModel, Field

# before ingesting
class IngestRequest(BaseModel):
    directory:str = Field(default="data/documents")
    run_in_background:bool = Field(default=False)

# Response after done ingesiton
class IngestResponse(BaseModel):
    status:str
    chunks :int | None =None
    vector_store:str | None = None
    message :str |None = None


class UploadResponse(BaseModel):
    filename: str
    bytes :int
    ingestion:dict |None =None

