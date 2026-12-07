# NexusFlow Platform — Product Specifications

## Overview
NexusFlow is a self-hosted workflow automation engine. It connects internal APIs, databases, and SaaS tools through a visual builder and a programmatic SDK.

## Key Features
- **Visual Workflow Builder**: Drag-and-drop canvas for defining triggers, actions, and conditions.
- **Scheduled Jobs**: Cron-based execution with retry policies and dead-letter queues.
- **Webhook Ingestion**: Receive events from GitHub, Stripe, and custom HTTP sources.
- **Local RAG Module**: Built-in document retrieval powered by ChromaDB and BAAI/bge-small-en-v1.5 embeddings.

## Technical Requirements
- Python 3.10+
- Docker & Docker Compose
- 4 GB RAM minimum (8 GB recommended for embedding workloads)
- PostgreSQL 15 for metadata storage

## Integrations
| Integration | Direction | Auth Method |
|-------------|-----------|-------------|
| GitHub | Bidirectional | OAuth App |
| Slack | Outgoing | Bot Token |
| PostgreSQL | Read/Write | Connection string |
| S3-compatible storage | Read/Write | Access key + secret |
