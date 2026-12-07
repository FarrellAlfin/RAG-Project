# Capacity Planning

## Current Usage
| Metric | Current | Threshold | Action |
|--------|---------|-----------|--------|
| CPU usage | 45% | 75% | Scale up |
| Memory usage | 60% | 80% | Scale up |
| Disk usage | 35% | 70% | Clean up or expand |
| ChromaDB collection size | 50k chunks | 500k chunks | Consider sharding |
| API requests/day | 50k | 500k | Evaluate caching |

## Scaling Triggers
- Vertical scaling: When CPU or memory exceeds 75% for 1 week
- Horizontal scaling: When API latency p99 > 1 second for 1 hour
- Database scaling: When connection pool > 80% utilized

## Q3 2026 Plans
- Add second ChromaDB node for read replicas
- Implement Redis caching for frequent queries
- Migrate to managed PostgreSQL (RDS)
- Add CDN for static assets

## Contact
Platform Team: platform@nexusflow.internal
