"""
Generation layer.

Tries to use a local LLM via Ollama. If Ollama is unavailable, falls back
to an extractive answer that returns the most relevant chunk with citation.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from config import USE_OLLAMA, OLLAMA_MODEL, OLLAMA_BASE_URL


def build_prompt(query, contexts):
    """
    Build a RAG prompt from the user query and retrieved chunks.
    Each chunk is labelled with its source file for citation transparency.
    """
    context_blocks = []
    for doc, _score in contexts:
        source = doc.metadata.get("source", "unknown")
        context_blocks.append(
            f"[Source: {source}]\n{doc.page_content}"
        )
    context_text = "\n\n---\n\n".join(context_blocks)

    return (
        "You are a helpful assistant for NexusFlow. "
        "Answer the user's question using ONLY the provided context. "
        "If the answer is not in the context, say you don't know. "
        "Cite your sources by mentioning the document names.\n\n"
        f"Context:\n{context_text}\n\n"
        f"Question: {query}\n\n"
        "Answer:"
    )


def generate_with_ollama(prompt):
    """Send the prompt to a local Ollama instance."""
    try:
        import requests
    except ImportError:
        return "[LLM unavailable: 'requests' package not installed]"

    try:
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/generate",
            json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False},
            timeout=60,
        )
        response.raise_for_status()
        return response.json().get("response", "").strip()
    except Exception as exc:
        return f"[LLM unavailable: {exc}]"


def generate_extractive(query, contexts):
    """
    Fallback answer when no LLM is available.

    Returns the top chunk verbatim with its source cited.
    """
    if not contexts:
        return (
            "I couldn't find any relevant information in the indexed documents. "
            "Try rephrasing your question or check that ingestion has run."
        )

    top_doc, _score = contexts[0]
    source = top_doc.metadata.get("source", "unknown")
    content = top_doc.page_content.strip()

    return (
        f"(No local LLM detected — extractive fallback)\n\n"
        f"Based on the document **{source}**, here is the most relevant passage:\n\n"
        f"{content[:800]}"
    )


def generate(query, contexts):
    """Generate an answer using Ollama if available, else extractive fallback."""
    if USE_OLLAMA:
        prompt = build_prompt(query, contexts)
        return generate_with_ollama(prompt)
    return generate_extractive(query, contexts)