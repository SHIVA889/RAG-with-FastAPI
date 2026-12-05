from langchain_community.document_loaders import PyPDFLoader, TextLoader
from pathlib import Path

SUPPORTED={".md", ".txt",".pdf"}

def laod_document(directory:str):
    docs=[]
    for path in Path(directory).glob("*"):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED:
            continue
        loader = PyPDFLoader(str(path)) if path.suffix.lower()  == ".pdf" else TextLoader(str(path), encoding="utf-8")
        loaded = loader.load()
        for doc in loaded:
            doc.metadata["source"] = path.name

        docs.extend(loaded)
    return docs

