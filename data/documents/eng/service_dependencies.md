# Service Dependencies

## Internal Services
| Service | Port | Protocol | Dependency |
|---------|------|----------|------------|
| API Gateway | 8000 | HTTP | None |
| Workflow Engine | 8001 | gRPC | PostgreSQL, Redis |
| ChromaDB | 8000 | HTTP | None |
| Embedding Worker | - | Python | ChromaDB |

## External Dependencies
| Service | Purpose | Fallback |
|---------|---------|----------|
| GitHub OAuth | Authentication | None |
| Slack API | Notifications | Email |
| S3-compatible storage | Document backups | Local disk |
| Docker Hub | Base images | Local registry |

## Health Checks
```bash
curl http://localhost:8000/health
# Returns: {"status": "healthy", "services": {"chroma": "up", "postgres": "up"}}
```
