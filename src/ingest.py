"""
Ingestion pipeline:

1. Load all .md files from data/documents/
2. Split into chunks with RecursiveCharacterTextSplitter
3. Embed with BAAI/bge-small-en-v1.5
4. Persist into ChromaDB (local, serverless)
"""
from pathlib import Path
import sys

# Allow running as `python src/ingest.py` from project root
sys.path.insert(0, str(Path(__file__).resolve().parent))

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from config import (
    DOCUMENTS_DIR,
    CHROMA_PERSIST_DIR,
    COLLECTION_NAME,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
)
from embeddings import get_embedding_model


def load_documents():
    """Load every markdown file in data/documents/ recursively."""
    loader = DirectoryLoader(
        str(DOCUMENTS_DIR),
        glob="**/*.md",
        loader_cls=TextLoader,
        loader_kwargs={"encoding": "utf-8"},
        show_progress=True,
    )
    documents = loader.load()
    print(f"Loaded {len(documents)} document(s) from {DOCUMENTS_DIR}")
    return documents


def split_documents(documents):
    """Split documents into overlapping chunks."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    chunks = splitter.split_documents(documents)
    print(f"Split into {len(chunks)} chunk(s) "
          f"(chunk_size={CHUNK_SIZE}, overlap={CHUNK_OVERLAP})")
    return chunks


def ingest():
    """Run the full ingestion pipeline."""
    documents = load_documents()
    if not documents:
        print("No documents found. Add .md files to data/documents/ first.")
        return 0

    chunks = split_documents(documents)

    embedding = get_embedding_model()

    vectorstore = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding,
        persist_directory=str(CHROMA_PERSIST_DIR),
    )

    vectorstore.add_documents(chunks)

    print(f"Successfully ingested {len(chunks)} chunk(s) into ChromaDB.")
    return len(chunks)


if __name__ == "__main__":
    ingest()
