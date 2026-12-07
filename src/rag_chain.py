"""
RAG chain orchestrator.

Ties retrieval and generation together, and packages the answer with
source metadata so recruiters (and users) can see where info came from.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from retrieval import retrieve
from generator import generate


def run_rag(query, k=5):
    """
    Run a full RAG pass:
      1. Retrieve top-k chunks from ChromaDB
      2. Generate an answer (local LLM or extractive fallback)
      3. Return answer + source list
    """
    contexts = retrieve(query, k=k)
    answer = generate(query, contexts)

    sources = []
    for doc, score in contexts:
        sources.append({
            "source": Path(doc.metadata.get("source", "unknown")).name,
            "content_preview": doc.page_content[:200].replace("\n", " "),
            "score": float(score),
        })

    return {
        "answer": answer,
        "sources": sources,
    }


if __name__ == "__main__":
    result = run_rag("How do I reset my password?")
    print("ANSWER:\n", result["answer"])
    print("\n--- SOURCES ---")
    for s in result["sources"]:
        print(f"- {s['source']} (score: {s['score']:.4f})")
