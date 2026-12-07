# Monitoring and Observability

## Dashboards
| Dashboard | URL | Description |
|-----------|-----|-------------|
| System Overview | http://grafana.nexusflow.internal/d/system | CPU, memory, disk across all services |
| API Latency | http://grafana.nexusflow.internal/d/api | Request latency by endpoint |
| Error Rates | http://grafana.nexusflow.internal/d/errors | 4xx and 5xx error rates |
| ChromaDB Metrics | http://grafana.nexusflow.internal/d/vectordb | Vector store query latency and cache hit rate |

## Alerts
Critical alerts are sent to #platform-alerts on Slack:
- CPU > 85% for 5 minutes
- Memory > 90% for 5 minutes
- API error rate > 5% for 2 minutes
- ChromaDB connection failures

## Logs
Application logs are centralized in Elasticsearch:
- `nexusflow-app-*`: Application logs
- `nexusflow-chroma-*`: ChromaDB logs
- `nexusflow-nginx-*`: Web server logs

Access: http://kibana.nexusflow.internal
