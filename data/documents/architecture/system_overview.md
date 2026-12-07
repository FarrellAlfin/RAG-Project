# NexusFlow System Overview

## High-Level Architecture
Client -> API Gateway -> Services -> Database/Vector Store

## Components
### API Gateway
- Authentication and authorization
- Rate limiting
- Request routing
- SSL termination

### Workflow Engine
- Cron-based scheduling
- Step execution
- Retry logic
- Dead letter queues

### RAG Module
- Document ingestion
- Text chunking (RecursiveCharacterTextSplitter)
- Embedding generation (bge-small-en-v1.5)
- Vector storage (ChromaDB)
- Semantic search

## Data Flow
1. User creates workflow via API
2. Workflow stored in PostgreSQL
3. Trigger fires (cron/webhook)
4. Engine executes steps
5. Results stored and notifications sent

## Contact
Platform Team: platform@nexusflow.internal
