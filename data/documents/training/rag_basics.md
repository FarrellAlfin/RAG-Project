# RAG Basics Training

## What is RAG?
RAG (Retrieval-Augmented Generation) combines information retrieval with text generation. Instead of relying solely on the model's training data, RAG retrieves relevant documents from a knowledge base and uses them as context for answering questions.

## How NexusFlow RAG Works
1. **Ingest**: Documents are loaded and split into chunks
2. **Embed**: Each chunk is converted to a vector using bge-small-en-v1.5
3. **Store**: Vectors are stored in ChromaDB with metadata
4. **Retrieve**: User query is embedded and compared to stored vectors
5. **Generate**: Top chunks are passed to an LLM with the user's question

## Chunking Strategy
We use RecursiveCharacterTextSplitter which tries to split on:
1. Paragraphs (

)
2. Lines (
)
3. Sentences (. )
4. Words ( )
5. Characters

Configuration: chunk_size=500, overlap=50

## Embedding Model
- Model: BAAI/bge-small-en-v1.5
- Size: ~33 MB
- Dimension: 384
- Device: CPU
- Normalization: L2-normalized for cosine similarity

## Vector Database
- Database: ChromaDB
- Collection: nexusflow_docs
- Similarity: Cosine
- Persistence: Local disk

## Best Practices
- Keep documents focused on single topics
- Use clear headings for better chunk boundaries
- Update documents when processes change
- Test search queries after adding new documents

## Contact
AI Team: ai-team@nexusflow.internal
Training: training@nexusflow.internal
