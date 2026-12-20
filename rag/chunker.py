from langchain_text_splitters import RecursiveCharacterTextSplitter
from  core.config import settings
from langchain_text_splitters import MarkdownHeaderTextSplitter

    
def splite_docs(document):
    header_to_split_on  =[
        ("#", "h1"),
        ("##", "h2"),
        ("###", "h3"),
    ]
    header_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=header_to_split_on,
        strip_headers=False
    )


    size_splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.CHUNK_SIZE,
        chunk_overlap=settings.CHUNK_OVERLAP,
        add_start_index=True
    )

    structured_docs = []
    for doc in document:
        # user markdown header splitting for pdfs(parsed by docling) and markdown files
        if doc.metadata.get("file_type") in {"pdf", "md"}:
            header_chunks = header_splitter.split_text(doc.page_content)
            for chunk in header_chunks:
                # merge  original file metadata (source, file_type) with header metadata(h1, h2 ,h3)
                chunk.metadata ={**doc.metadata, **chunk.metadata}
            structured_docs.extend(header_chunks)
        else:
            # plain .txt files go stright through without header splitting
            structured_docs.append(doc)

    return size_splitter.split_documents(structured_docs)