"""
Embedding model loader.

Uses BAAI/bge-small-en-v1.5 via sentence-transformers, exposed through
LangChain's HuggingFaceEmbeddings so it plugs directly into ChromaDB.
"""
from langchain_community.embeddings import HuggingFaceEmbeddings
from config import EMBEDDING_MODEL_NAME


def get_embedding_model():
    """Return a LangChain-compatible embedding model running on CPU."""
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL_NAME,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )
