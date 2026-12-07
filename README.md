# NexusFlow Local RAG

A fully local Retrieval-Augmented Generation (RAG) system built for a
software engineering portfolio. Every component — document loading,
chunking, embedding, vector storage, and generation — runs on your
machine with no external API calls.

## Stack

| Layer | Technology |
|-------|------------|
| Framework | LangChain |
| Chunking | `RecursiveCharacterTextSplitter` |
| Embedding | `BAAI/bge-small-en-v1.5` (sentence-transformers, CPU) |
| Vector DB | ChromaDB (persistent, local) |
| Generation | Local LLM via Ollama (optional) with extractive fallback |
| Language | Python 3.10+ |

## Project structure

```
rag_portfolio/
+-- data/
¦   +-- documents/          # Markdown corpus (ingestion input)
¦   +-- chroma_db/          # ChromaDB persistent storage (created at runtime)
+-- src/
¦   +-- config.py           # Paths, model names, chunking / retrieval settings
¦   +-- embeddings.py       # BAAI/bge-small-en-v1.5 loader
¦   +-- ingest.py           # Load ? split ? embed ? store pipeline
¦   +-- retrieval.py        # ChromaDB similarity search
¦   +-- generator.py        # Local LLM (Ollama) + extractive fallback
¦   +-- rag_chain.py        # Orchestrates retrieve ? generate
¦   +-- cli.py              # Command-line interface
+-- tests/
¦   +-- test_ingest.py
+-- app.py                  # Optional Streamlit / Gradio demo UI
+-- requirements.txt
+-- README.md
+-- DESIGN.md               # System design notes (recruiter-facing)
```

## Quick start

### 1. Install dependencies

```bash
cd rag_portfolio
pip install -r requirements.txt
```

### 2. Ingest the documents

```bash
python src/ingest.py
```

This loads all `.md` files from `data/documents/`, splits them with
`RecursiveCharacterTextSplitter`, embeds them with `bge-small-en-v1.5`,
and writes the vectors to `data/chroma_db/`.

### 3. Ask a question

```bash
# Single question
python src/cli.py "How do I reset my password?"

# Interactive mode
python src/cli.py --interactive
```

### 4. Run the tests

```bash
python -m tests.test_ingest
```

## What this demonstrates to recruiters

- **Data ingestion**: unstructured markdown ? structured chunks with metadata
- **Embedding**: local sentence-transformers model, no API keys required
- **Vector storage**: persistent ChromaDB with cosine similarity
- **Retrieval**: top-k semantic search with source traceability
- **Generation**: RAG prompt engineering with citation of source documents
- **Graceful degradation**: works with or without a local LLM
- **System design**: documented trade-offs in `DESIGN.md`

## Notes

- The first run downloads `BAAI/bge-small-en-v1.5` from HuggingFace (~33 MB).
  After that, everything works offline.
- To use the LLM generator, install [Ollama](https://ollama.com) and pull a
  model (e.g. `ollama pull llama3.2:3b`), then set `USE_OLLAMA = True` in
  `src/config.py`. Without Ollama, the system uses the extractive fallback.
