# Troubleshooting Guide

## ChromaDB will not start
**Symptom:** `ConnectionRefusedError` when connecting to Chroma.
**Fix:** Ensure port 8000 is free. Check `docker compose logs chroma` for bind errors. Persistent data lives in `./chroma_data/`.

## Embedding model fails to load
**Symptom:** `OSError: Can't load tokenizer for 'BAAI/bge-small-en-v1.5'`.
**Fix:** You need internet for the first download. After that, set `TRANSFORMERS_OFFLINE=1` and the model loads from the local HuggingFace cache.

## Poor retrieval quality
**Symptom:** Search returns irrelevant chunks.
**Fix:**
- Increase `chunk_overlap` in `config.py` (try 100–200).
- Try a larger `k` value in retrieval (default is 5).
- Verify documents were ingested with the same embedding model used at query time.

## Ingestion skipped files
**Symptom:** Only some markdown files appear in search results.
**Fix:** Confirm file extensions match the glob pattern in `ingest.py` (default: `*.md`). Check for empty files, which are skipped during splitting.
