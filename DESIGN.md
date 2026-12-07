# System Design — NexusFlow Local RAG

## Goals

1. **100% local** — no cloud APIs, no data leaves the machine.
2. **Interview-ready** — every architectural decision is explicit and
   justifiable to a recruiter.
3. **Extensible** — swap the chunker, embedding model, vector DB, or LLM
   without rewriting the whole system.

## Architecture

```
+-------------+      +--------------+      +-----------------+
¦   User      ¦----?¦   Query      ¦----?¦   Retrieval     ¦
¦   Question  ¦      ¦   (CLI)      ¦     ¦   (ChromaDB)    ¦
+-------------+      +--------------+      +-----------------+
                                                   ¦
                                                   ?
+-------------+      +--------------+      +-----------------+
¦  Response   ¦?----¦  Generator   ¦?-----¦  Top-k chunks   ¦
¦  + citations¦     ¦  (Ollama     ¦     ¦  + metadata     ¦
+-------------+      ¦   or extractive)   +-----------------+
                                                   ?
                                                   ¦
+-------------+      +--------------+      +-----------------+
¦ Raw docs    ¦----?¦  Ingestion   ¦----?¦  Embedding      ¦
¦ (.md files) ¦     ¦  pipeline    ¦     ¦  (bge-small)    ¦
+-------------+      ¦  (LangChain  ¦     +-----------------+
                     ¦   splitter)  ¦              ¦
                     +--------------+              ?
                                                +-------------+
                                                ¦ ChromaDB    ¦
                                                ¦ (local disk)¦
                                                +-------------+
```

## Component responsibilities

| Module | Responsibility |
|--------|----------------|
| `config.py` | Single source of truth for paths, model names, chunk size, overlap, top-k |
| `embeddings.py` | Loads `BAAI/bge-small-en-v1.5` on CPU, L2-normalizes embeddings |
| `ingest.py` | Loads markdown ? `RecursiveCharacterTextSplitter` ? ChromaDB |
| `retrieval.py` | Cosine-similarity search, returns chunks + distance scores |
| `generator.py` | Prompts local Ollama LLM; falls back to extractive citation |
| `rag_chain.py` | Orchestrates retrieve ? generate ? package with sources |

## Key design decisions

### 1. Chunking: `RecursiveCharacterTextSplitter`

Why: It tries to split on paragraphs (`\n\n`), then lines (`\n`),
then sentences (`. `), then words, then characters. This keeps
semantically related text together better than fixed-size splitting.

Trade-offs to discuss:
- **chunk_size = 500**: Small enough to keep embeddings dense and
  precise; large enough to retain context.
- **chunk_overlap = 50**: Prevents cutting a thought in half across
  chunk boundaries.
- **Recursive separators**: Respects document structure (headers,
  lists) instead of blindly cutting mid-sentence.

### 2. Embedding: `BAAI/bge-small-en-v1.5`

Why: ~33 MB, strong MTEB retrieval scores, runs entirely on CPU, and
is designed for semantic search (not just general text similarity).

Important detail: We call `encode_kwargs={"normalize_embeddings": True}`
so ChromaDB's cosine similarity works correctly with bge's expected
input normalization.

### 3. Vector DB: ChromaDB

Why: Serverless, persists to a local directory (`data/chroma_db/`),
zero infrastructure to manage, and integrates cleanly with LangChain.

### 4. Generation: Ollama + extractive fallback

Why Ollama: Runs a local LLM (e.g. `llama3.2:3b`) with no API key.

Why fallback: A portfolio project should work out of the box for a
recruiter who doesn't want to install Ollama. The extractive path
returns the top chunk with its source cited, proving the retrieval
works even without generation.

### 5. Metadata + citations

Every chunk carries `source` (the original file path). The final
answer lists which documents contributed, so the system is auditable
— a key requirement for production RAG.

## Evaluation ideas (portfolio talking points)

- **Recall@K**: Does the correct document appear in the top 5 results?
- **Golden set**: Hand-write 10 question/answer pairs; grade LLM output
  against them manually.
- **Chunk size sweep**: Try 250 / 500 / 1000 and measure how answer
  quality changes.
- **Failure mode**: Ask an out-of-scope question (e.g. "What's the
  weather?") and verify the system says it doesn't know.

## Future improvements

- Add re-ranking (e.g. cross-encoder) on top of Chroma results.
- Add hybrid search (BM25 + vector) for keyword-heavy queries.
- Add a Streamlit UI for live demos.
- Add document deletion / re-ingestion for changed files.
