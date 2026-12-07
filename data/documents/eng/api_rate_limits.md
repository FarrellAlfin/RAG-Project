# API Rate Limits

## Default Limits
| Endpoint | Requests per Minute | Requests per Hour |
|----------|---------------------|-------------------|
| POST /workflows | 60 | 1000 |
| GET /workflows/{id}/runs | 120 | 2000 |
| GET /search | 30 | 500 |
| POST /ingest/documents | 10 | 100 |

## Authentication
Rate limits are applied per API key. Authenticated users get higher limits than anonymous requests.

## Headers
Response headers include rate limit information:
- `X-RateLimit-Limit`: Maximum requests allowed
- `X-RateLimit-Remaining`: Requests remaining in current window
- `X-RateLimit-Reset`: Unix timestamp when limit resets

## Exceeding Limits
When a rate limit is exceeded, the API returns HTTP 429 with a `Retry-After` header indicating seconds to wait.

## Requesting Higher Limits
Contact platform@nexusflow.internal to request increased rate limits for production workloads.
