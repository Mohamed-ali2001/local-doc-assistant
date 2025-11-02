# Local Document AI Assistant

A **fully local RAG (Retrieval-Augmented Generation)** application that lets you
upload PDF or text documents and ask natural-language questions about them.  
All processing runs **on your machine** — no external API calls, no tokens, no cloud cost.

Built with:

- **LLaMA 3 (via Ollama)** – local large-language-model inference  
- **FastAPI** – backend API for ingestion and querying  
- **Streamlit** – simple interactive web UI  
- **Chroma** – local vector database for document retrieval  
- **Sentence-Transformers** – text embeddings for semantic search  

---

## Features

- Upload or paste documents (PDF or plain text)  
- Vectorize and store chunks locally using Chroma  
- Query documents with LLaMA 3 through Ollama  
- Inspect retrieved contexts for transparency  
- 100 % offline once models are downloaded  
- Run everything in Docker for easy sharing  

---

## Project Structure

```
local-doc-assistant/
├── api/                # FastAPI backend (ingest & ask endpoints)
├── rag/                # RAG logic: chunking, embeddings, vector store, prompts
├── ui/                 # Streamlit interface (frontend)
├── data/               # Documents to ingest (mounted but ignored in Git)
├── chroma_db/          # Persistent vector database (auto-created)
├── docker-compose.yml  # Compose file to run API + UI
├── requirements.txt    # Python dependencies
└── README.md
```

---

##  How It Works

1. **Ingestion phase**
   - You upload a document or paste text through the UI.  
   - FastAPI splits it into chunks → embeds with Sentence-Transformers → stores in Chroma.

2. **Query phase**
   - You ask a question in the Streamlit interface.  
   - FastAPI retrieves the most relevant chunks → builds a RAG prompt → sends it to LLaMA 3 (running locally in Ollama).  
   - The answer and the retrieved contexts are displayed in the UI.

---

##  Running the App with Docker

### 1️ Requirements

Before running, install:

- [Docker Desktop](https://www.docker.com)  
- [Ollama](https://ollama.com/download) (for the local LLaMA 3 model)

Make sure Ollama is running:

```bash
ollama --version
```

and pull the model (first time only):

```bash
ollama pull llama3
```

>  Ollama listens on `http://localhost:11434` — the containers will connect to it.

---

### 2️ Clone the Repository

```bash
git clone https://github.com/Mohamed-ali2001/local-doc-assistant.git
cd local-doc-assistant
```

---

### 3️ Build and Run with Docker Compose

From the project root, run:

```bash
docker compose up --build
```

This will:

- build two containers:
  - `docai-api` → FastAPI backend (port 8000)
  - `docai-ui` → Streamlit frontend (port 8501)
- automatically connect them inside a local network
- mount the `chroma_db/` folder to persist the vector store

Once built, you’ll see logs from both services.

---

### Access the App

Open your browser:

- **Streamlit UI:** [http://localhost:8501](http://localhost:8501)  
- **FastAPI Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)

> The Streamlit interface already points to the FastAPI service inside Docker.

---

### 5️ How to Use It

1. **Ingest documents**
   - Go to the **“Ingest documents”** section.
   - Upload a PDF or paste text.
   - The backend splits it into chunks and stores embeddings in Chroma.

2. **Ask questions**
   - Type a question in the **“Ask your documents”** section.
   - The system retrieves the most relevant passages and asks LLaMA 3 to generate an answer.
   - The UI shows both the answer and the original sources for transparency.

---

### 6️ Stop Containers

To stop everything:

```bash
docker compose down
```

Your vector database persists in the `chroma_db/` folder, so ingested docs remain available next time.

---

## Environment Variables

| Variable | Default | Description |
|-----------|----------|-------------|
| `OLLAMA_URL` | `http://host.docker.internal:11434` | How the API container reaches Ollama on the host |
| `LLM_MODEL` | `llama3` | Model name pulled in Ollama |
| `API_URL` | `http://api:8000/v1` | How the UI reaches the API inside Docker |

All are pre-set in `docker-compose.yml`, so you normally don’t need to change them.

---





## Tools

- [Ollama](https://ollama.com) for local LLM serving  
- [FastAPI](https://fastapi.tiangolo.com) for the backend framework  
- [Streamlit](https://streamlit.io) for the UI  
- [Chroma](https://www.trychroma.com) for vector storage  
- [Sentence-Transformers](https://www.sbert.net/) for embeddings  
