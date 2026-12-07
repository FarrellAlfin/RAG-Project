# Webhook Integration

## Available Events
| Event | Description | Payload |
|-------|-------------|---------|
| workflow.created | New workflow created | workflow object |
| workflow.updated | Workflow modified | workflow object |
| workflow.deleted | Workflow removed | workflow ID |
| run.started | Workflow run began | run object |
| run.completed | Workflow run finished | run object + results |
| run.failed | Workflow run failed | run object + error |

## Webhook Payload Example
```json
{
  "event": "run.completed",
  "timestamp": "2026-01-15T10:30:00Z",
  "data": {
    "run_id": "550e8400-e29b-41d4-a716-446655440000",
    "workflow_id": "123e4567-e89b-12d3-a456-426614174000",
    "status": "success",
    "duration_ms": 4500
  }
}
```

## Setup
1. Register webhook URL in NexusFlow dashboard
2. Select events to subscribe to
3. Verify webhook signature for security
4. Handle retries (we retry up to 3 times)

## Security
- All webhooks signed with HMAC-SHA256
- Verify signature using your webhook secret
- Use HTTPS endpoints only

## Contact
Integrations: integrations@nexusflow.internal
