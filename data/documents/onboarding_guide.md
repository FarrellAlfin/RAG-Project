# New Engineer Onboarding Guide

## Week 1: Setup
1. Clone the NexusFlow repository: `git clone https://github.com/nexusflow/platform.git`
2. Copy `.env.example` to `.env` and fill in your local credentials.
3. Run `docker compose up -d` to start PostgreSQL and ChromaDB.
4. Install Python dependencies: `pip install -r requirements.txt`
5. Verify the embedding model downloads: `python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('BAAI/bge-small-en-v1.5')"`

## Week 2: First Contribution
- Pick an issue labeled `good first issue`.
- Write tests before implementation.
- Update `DESIGN.md` if you change system architecture.
- Request review from your squad lead.

## Access
- Internal docs: `https://wiki.nexusflow.internal`
- Observability dashboard: `http://localhost:3000` (Grafana)
- Vector DB admin: ChromaDB runs on port 8000 by default
