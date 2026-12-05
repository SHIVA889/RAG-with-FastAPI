from langchain_text_splitters import RecursiveCharacterTextSplitter
from  core.config import settings

def splite_docs(document):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.CHUNK_SIZE,
        chunk_overlap=settings.CHUNK_OVERLAP,
        add_start_index=True
    )
    return splitter.split_documents(document)