# Incident Response Runbook

## Severity Levels
| Severity | Definition | Response Time | Escalation |
|----------|------------|---------------|------------|
| SEV-1 | Complete service outage | 15 minutes | Platform Lead + VP Engineering |
| SEV-2 | Major feature degraded | 30 minutes | Platform Lead |
| SEV-3 | Minor issue, workaround available | 2 hours | On-call engineer |
| SEV-4 | Cosmetic or low impact | Next business day | Team lead |

## SEV-1 Response Steps
1. Acknowledge the alert in PagerDuty
2. Create an incident channel in Slack (#incident-<timestamp>)
3. Post initial status update to stakeholders
4. Investigate root cause using Grafana and logs
5. Implement mitigation or rollback
6. Verify service restoration
7. Post-mortem within 48 hours

## Communication Template
```
INCIDENT: <service> is experiencing <impact>
SEVERITY: <SEV-1/2/3/4>
STARTED: <time>
CURRENT STATUS: <investigating/mitigated/resolved>
UPDATE: <next update time>
```

## On-Call Rotation
Primary: platform-oncall@nexusflow.internal
Secondary: platform-secondary@nexusflow.internal
