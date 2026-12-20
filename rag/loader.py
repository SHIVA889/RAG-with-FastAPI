from langchain_community.document_loaders import PyPDFLoader, TextLoader
from pathlib import Path
from docling.document_converter import DocumentConverter
from langchain_core.documents import Document


SUPPORTED={".md", ".txt",".pdf"}

def laod_document(directory:str):
    docs=[]
    converter = DocumentConverter()
    for path in Path(directory).glob("*"):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED:
            continue

        ext = path.suffix.lower()
        if ext == ".pdf":
            # Parse pdf into clean markdown
            result = converter.convert(str(path))
            markdown_text = result.document.export_to_markdown()

            # Wrap in a langchain document so it matches textloader's output format 
            loaded =[
                Document(
                    page_content=markdown_text,
                    metadata = {"source":path.name, "file_type":"pdf"}
                )
            ]
            docs.extend(loaded)
        else:

            loader = TextLoader(str(path), encoding="utf-8")
            loaded = loader.load()
            for doc in loaded:
                doc.metadata["source"] = path.name
                doc.metadata["file_type"] = ext.lstrip(".")
            docs.extend(loaded)
    return docs

