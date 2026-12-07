"""
Configuration for the NexusFlow local RAG system.

All paths are resolved relative to this file so the project works
regardless of your current working directory.
"""
from pathlib import Path

# ---------------------------------------------------------------------------
# Project paths
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DOCUMENTS_DIR = DATA_DIR / "documents"
CHROMA_PERSIST_DIR = DATA_DIR / "chroma_db"

# ---------------------------------------------------------------------------
# Embedding model (runs 100% locally via sentence-transformers)
# ---------------------------------------------------------------------------
EMBEDDING_MODEL_NAME = "BAAI/bge-small-en-v1.5"

# ---------------------------------------------------------------------------
# Chunking settings (RecursiveCharacterTextSplitter)
# ---------------------------------------------------------------------------
CHUNK_SIZE = 500          # max characters per chunk
CHUNK_OVERLAP = 50        # characters shared between adjacent chunks

# ---------------------------------------------------------------------------
# Retrieval settings
# ---------------------------------------------------------------------------
TOP_K = 5                 # number of chunks to retrieve per query
COLLECTION_NAME = "nexusflow_docs"

# ---------------------------------------------------------------------------
# Generator settings
# ---------------------------------------------------------------------------
USE_OLLAMA = True         # set False to use the extractive fallback only
OLLAMA_MODEL = "llama3.2:3b"
OLLAMA_BASE_URL = "http://localhost:11434"

# ---------------------------------------------------------------------------
# Ensure directories exist on import
# ---------------------------------------------------------------------------
CHROMA_PERSIST_DIR.mkdir(parents=True, exist_ok=True)
DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)
