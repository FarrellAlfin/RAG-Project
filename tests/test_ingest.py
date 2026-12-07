"""
Basic tests for the ingestion pipeline.
Run from project root:  python -m tests.test_ingest
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from ingest import load_documents, split_documents


def test_load_documents():
    docs = load_documents()
    assert len(docs) > 0, "No documents were loaded from data/documents/"
    for doc in docs:
        assert "source" in doc.metadata, "Document missing source metadata"


def test_split_documents():
    docs = load_documents()
    chunks = split_documents(docs)
    assert len(chunks) > 0, "Splitting produced zero chunks"
    for chunk in chunks:
        assert len(chunk.page_content.strip()) > 0, "Empty chunk produced"


if __name__ == "__main__":
    test_load_documents()
    test_split_documents()
    print("All ingestion tests passed.")
