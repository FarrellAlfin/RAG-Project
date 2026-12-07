# Data Flow Diagrams

## Document Ingestion Flow
User uploads .md file
→ Ingestion API (POST /ingest/documents)
→ DirectoryLoader reads files
→ RecursiveCharacterTextSplitter (chunk_size=500, overlap=50)
→ HuggingFaceEmbeddings (BAAI/bge-small-en-v1.5)
→ ChromaDB (persistent storage)
→ Vector indexed for search

## Query Flow
User asks question
→ RAG Chain
  → Retrieve (ChromaDB similarity_search)
    Returns top-k chunks with scores
  → Build prompt with context
  → Generate (Ollama llama3.2:3b)
    Returns answer with citations

## Error Handling
- ChromaDB unavailable: Return cached results or empty with warning
- Ollama unavailable: Fall back to extractive answer
- Embedding model missing: Download automatically on first use
- No relevant chunks: Return "I don't know" response

## Contact
AI Team: ai-team@nexusflow.internal
