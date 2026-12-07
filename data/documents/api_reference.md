# NexusFlow API Reference

## Base URL
`http://localhost:8000/api/v1`

## Authentication
All endpoints require a Bearer token. Generate one at `/auth/token` using your API key.

## Endpoints

### POST /workflows
Create a new workflow definition.
**Body:**
```json
{
  "name": "daily-report",
  "trigger": {"type": "cron", "expression": "0 9 * * *"},
  "steps": [
    {"id": "1", "type": "query_db", "config": {"sql": "SELECT * FROM sales"}},
    {"id": "2", "type": "send_slack", "config": {"channel": "#alerts"}}
  ]
}
```
**Response:** `201 Created` with workflow ID.

### GET /workflows/{id}/runs
List execution runs for a workflow.
**Query params:** `limit` (default 20), `status` (optional: success, failed, running).

### POST /ingest/documents
Ingest markdown files into the vector store for RAG retrieval.
**Body:** `{"paths": ["data/documents/*.md"]}`

### GET /search
Semantic search over ingested documents.
**Query params:** `q` (search query), `k` (number of results, default 5).
