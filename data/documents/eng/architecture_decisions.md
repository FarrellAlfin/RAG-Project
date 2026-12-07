# Architecture Decision Records (ADR)

## ADR-001: Use ChromaDB for Vector Storage
**Date**: 2024-01-15
**Status**: Accepted

### Context
We needed a local vector database for our RAG system that could run on developer laptops without cloud dependencies.

### Decision
Selected ChromaDB over Pinecone, Weaviate, and Milvus because:
- Serverless, no infrastructure to manage
- Python-native with LangChain integration
- Persists to local disk
- Zero configuration for local development

### Consequences
- Limited horizontal scaling compared to distributed vector DBs
- Single-node writes only
- Good enough for our current scale (thousands of documents)

## ADR-002: Use BAAI/bge-small-en-v1.5 for Embeddings
**Date**: 2024-01-20
**Status**: Accepted

### Context
We needed an embedding model that runs locally on CPU with good retrieval performance.

### Decision
Selected BAAI/bge-small-en-v1.5 (~33 MB) because:
- Strong MTEB retrieval scores
- Small enough for CPU inference
- Designed for semantic search
- No API key required

### Consequences
- Larger context windows may need chunking strategies
- CPU inference is slower than GPU but acceptable for our volume
