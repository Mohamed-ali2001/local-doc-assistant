# api/routes/ingest.py

from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel
from typing import Optional
from rag.chunking import chunk_text
from rag.embeddings import Embeddings
from rag.vectorstore import VectorStore
from pypdf import PdfReader
import io

router = APIRouter()

# load heavy stuff once (embeddings, vector store)
emb_model = Embeddings()
vs = VectorStore()

class IngestTextRequest(BaseModel):
    text: str
    source: Optional[str] = "manual"

@router.post("/ingest-text")
def ingest_text(req: IngestTextRequest):
    # 1) chunk
    chunks = chunk_text(req.text)
    # 2) embed
    embs = emb_model.embed(chunks)
    # 3) store
    metadatas = [{"source": req.source} for _ in chunks]
    vs.add_texts(chunks, embs, metadatas=metadatas)
    return {"status": "ok", "chunks_added": len(chunks)}

@router.post("/ingest-pdf")
async def ingest_pdf(file: UploadFile = File(...)):
    # read bytes
    content = await file.read()
    pdf = PdfReader(io.BytesIO(content))

    # extract text
    all_text = ""
    for page in pdf.pages:
        all_text += page.extract_text() + "\n"

    chunks = chunk_text(all_text)
    embs = emb_model.embed(chunks)
    metadatas = [{"source": file.filename} for _ in chunks]
    vs.add_texts(chunks, embs, metadatas=metadatas)

    return {"status": "ok", "chunks_added": len(chunks), "source": file.filename}
