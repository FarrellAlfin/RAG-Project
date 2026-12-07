"""
Retrieval layer.

Queries ChromaDB for the top-k most similar chunks to a user question.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from langchain_chroma import Chroma
from config import CHROMA_PERSIST_DIR, COLLECTION_NAME, TOP_K
from embeddings import get_embedding_model


def get_vectorstore():
    """Open the existing persistent ChromaDB collection."""
    embedding = get_embedding_model()
    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding,
        persist_directory=str(CHROMA_PERSIST_DIR),
    )


def retrieve(query, k=TOP_K):
    """
    Return the top-k most similar document chunks for a query.

    Returns a list of (Document, score) tuples.
    """
    vectorstore = get_vectorstore()
    results = vectorstore.similarity_search_with_score(query, k=k)
    print(f"Retrieved {len(results)} chunk(s) for query: {query!r}")
    return results
