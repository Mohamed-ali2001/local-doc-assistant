# rag/prompts.py

from typing import List, Dict

def build_rag_prompt(question: str, contexts: List[Dict], style: str = "default") -> str:
    """
    Build a prompt that:
    - gives the model the retrieved chunks
    - asks it to answer ONLY from them
    - asks it to cite sources like [1], [2], ...

    contexts: list of dicts like:
        {"document": "...", "metadata": {"source": "file.pdf"}}
    """
    sources_txt = []
    for i, ctx in enumerate(contexts, start=1):
        source = ctx.get("metadata", {}).get("source", f"chunk-{i}")
        doc = ctx.get("document", "")
        sources_txt.append(f"[{i}] (source: {source})\n{doc}")

    sources_block = "\n\n".join(sources_txt)

    system_msg = (
        "You are a helpful assistant. "
        "Answer ONLY using the sources below. "
        "If the answer is not in the sources, say you don't know. "
        "Cite sources like [1], [2]."
    )

    prompt = f"""{system_msg}

Question: {question}

Sources:
{sources_block}

Answer:"""

    return prompt
