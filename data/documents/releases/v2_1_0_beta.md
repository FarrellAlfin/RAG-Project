# Release Notes v2.1.0 (Beta)

## Release Date
July 10, 2026

## New Features
### RAG Re-ranking
- Cross-encoder re-ranking for improved search relevance
- Configurable re-ranking model
- 25% improvement in retrieval quality (internal testing)

### Hybrid Search
- Combine vector search with BM25 keyword search
- Better results for exact phrase matching
- Configurable weights for vector vs keyword

### Document Chunking Strategies
- Recursive character splitting (default)
- Sentence-based splitting
- Paragraph-based splitting
- Custom separators per document type

## Improvements
- Faster embedding inference (quantized model)
- Improved ChromaDB query performance
- Better error messages for failed ingestion

## Known Issues
- Re-ranking adds ~200ms latency per query
- Hybrid search not yet available in local-only mode
- Document reranking requires additional RAM (512MB+)

## Feedback
Send feedback to: ai-team@nexusflow.internal
Slack: #ai-feedback
