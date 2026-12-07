# Developer Environment Setup

## Prerequisites
- macOS 13+, Windows 11, or Linux (Ubuntu 22.04+)
- Docker Desktop 4.20+
- Python 3.10+
- Node.js 18+
- Git 2.40+

## Setup Steps
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env`
4. Start services: `docker compose up -d`
5. Run migrations: `python manage.py migrate`
6. Verify: `python -m pytest tests/ -x`

## Troubleshooting
- Docker not starting: Check Docker Desktop is running
- Port 8000 in use: `lsof -i :8000` to find conflicting process
- ChromaDB connection refused: Ensure chroma container is healthy
- Embedding model download fails: Check internet connection

## Verification
Run the health check: `curl http://localhost:8000/health`
Expected: `{"status": "healthy"}`

## Support
DevOps: devops@nexusflow.internal
Slack: #dev-help
