# rag/llm_client.py

import os
import requests

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
MODEL_NAME = os.getenv("LLM_MODEL", "llama3")

def generate_from_llm(prompt: str, model: str = None) -> str:
    """
    Call the local LLM (Ollama) and return the full generated text.
    We keep it simple: no streaming for now.
    """
    if model is None:
        model = MODEL_NAME

    url = f"{OLLAMA_URL}/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False  # easier to start with
    }

    resp = requests.post(url, json=payload)
    resp.raise_for_status()
    data = resp.json()
    return data["response"]
if __name__ == "__main__":
    prompt = "Explain Artificial intelligence in 3 bullet points."
    print(generate_from_llm(prompt))
