## RAG Support API (FastAPI + LangChain + Gemini)
An asynchronous Retrieval-Augmented Generation (RAG) backend built with FastAPI, LangChain, HuggingFace Embeddings, ChromaDB / Qdrant, and Google Gemini.
It ingests internal documents (.md, .txt, .pdf), stores their vector embeddings, and answers user questions strictly from the indexed documents with source 
citations — without reloading the embedding model or vector database on every request.

## Key Features

- **Fast Startup & Shared State (`lifespan`):** Loads the HuggingFace embedding model, vector store, and Gemini LLM **once** at server startup via FastAPI `lifespan` and injects them using `Depends()`.
- **Async-First Design:** Uses non-blocking `ainvoke` and `astream` (`StreamingResponse`) for Gemini calls, and offloads blocking document ingestion and vector search to worker threads with `asyncio.to_thread` and `BackgroundTasks`.
- **Swappable Vector Databases:** Switch between **ChromaDB** (local persistent storage) and **Qdrant** simply by changing `VECTOR_DB` in `.env` (Factory pattern).
- **Clean Layered Architecture:** Separated into `routers/`, `services/`, `schemas/`, `dependencies.py`, `core/`, and `rag/`.
- **Custom Error Handling & Logging:** Centralized configuration (`pydantic-settings`), structured logging, and custom domain exceptions mapped to clean JSON HTTP responses.

---


## Project Structure

```text
.
├── app/
│   ├── main.py                  # FastAPI app, lifespan startup/shutdown, router setup
│   ├── dependencies.py          # Dependency injection providers (Retriever, LLM, RagServices)
│   ├── routers/
│   │   ├── health.py            # GET /health
│   │   ├── ingest.py            # POST /ingest, POST /upload
│   │   └── rag.py               # POST /retriever, POST /ask, POST /ask/stream
│   ├── schemas/
│   │   ├── ingest.py            # Request/response models for ingestion & upload
│   │   └── rag.py               # Request/response models for retrieval & Q&A
│   └── services/
│       └── rag_services.py      # Core RAG orchestration & prompt building
├── core/
│   ├── config.py                # .env configuration (Settings)
│   ├── exceptions.py            # Custom exceptions & FastAPI error handlers
│   └── logging.py               # Logging setup
├── rag/
│   ├── loader.py                # Loads .md, .txt, and .pdf files
│   ├── chunker.py               # Splits documents into overlapping chunks
│   ├── embeddings.py            # HuggingFace embedding model setup
│   ├── ingestion.py             # End-to-end ingestion pipeline
│   ├── retriever.py             # Retriever class wrapping the vector store
│   └── vectorstore/
│       ├── factory.py           # Selects ChromaDB or Qdrant from config
│       ├── chroma_store.py      # ChromaDB integration
│       └── qdrant_store.py      # Qdrant integration
├── data/
│   └── documents/
│       └── data.md              # Sample company handbook & policy document
├── .env.example                 # Example environment variables
├── .gitignore
└── requirements.txt
```

---



## How to Start

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd <your-repo-folder>
```

### 2. Create and activate a virtual environment
**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Copy `.env.example` to `.env` and add your Gemini API key (from Google AI Studio):

**Windows (PowerShell):**
```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**
```bash
cp .env.example .env
```

Then open `.env` and update `API_KEY` (and choose your vector DB):
```env
API_KEY=your_gemini_api_key_here
LLM_MODEL=gemini-2.5-flash
VECTOR_DB=chromadb
```


### 5. Start the FastAPI server
```bash
uvicorn app.main:app --reload
```

### 6. Test the API in Swagger UI
Open your browser and go to:
**`http://127.0.0.1:8000/docs`**

Follow this order on your first run:
1. **`POST /ingest`** — Indexes the sample file in `data/documents/data.md` into the vector database.
2. **`POST /retriever`** — Tests semantic chunk search (no LLM call).
3. **`POST /ask`** — Ask a question (e.g., `"What is the notice period?"`) and get a grounded answer with sources.
4. **`POST /ask/stream`** — Streams the generated answer token by token.


## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Checks API status, active vector DB, and indexed chunk count |
| `POST` | `/ingest` | Loads, chunks, and embeds documents from a directory (sync thread or background task) |
| `POST` | `/upload` | Uploads a `.md`, `.txt`, or `.pdf` file to `data/documents` and optionally ingests it |
| `POST` | `/retriever` | Returns the top-k matching document chunks from the vector store |
| `POST` | `/ask` | Retrieves context and generates a grounded answer using Gemini |
| `POST` | `/ask/stream` | Streams the RAG answer token by token |



