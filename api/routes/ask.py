# api/routes/ask.py

from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Any
from rag.embeddings import Embeddings
from rag.vectorstore import VectorStore
from rag.prompts import build_rag_prompt
from rag.llm_client import generate_from_llm

router = APIRouter()

# load once (same logic as ingest)
emb_model = Embeddings()
vs = VectorStore()

class AskRequest(BaseModel):
    query: str
    k: int = 5   # how many chunks to retrieve

class AskResponse(BaseModel):
    answer: str
    contexts: List[Any]

@router.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    # 1) embed query
    q_emb = emb_model.embed([req.query])[0]

    # 2) search in vector DB
    results = vs.similarity_search(q_emb, k=req.k)

    # 3) build prompt for LLM
    prompt = build_rag_prompt(req.query, results)

    # 4) call local LLM
    answer = generate_from_llm(prompt)

    # 5) return answer + contexts (for UI)
    return AskResponse(
        answer=answer,
        contexts=results
    )
