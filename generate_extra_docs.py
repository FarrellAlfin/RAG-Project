"""Generate 11 more mock markdown documents to reach 50 new documents."""
from pathlib import Path

docs_dir = Path("data/documents")
docs_dir.mkdir(parents=True, exist_ok=True)

def write_doc(rel_path, content):
    full_path = docs_dir / rel_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Wrote {rel_path}")

# Additional Engineering docs
write_doc("eng/on_call_rotation.md", """# On-Call Rotation Schedule

## Rotation Schedule
The platform team on-call rotation runs weekly, Monday to Monday.

| Week | Primary | Secondary | Escalation |
|------|---------|-----------|------------|
| Week 1 | Alex Chen | Maya Patel | Jordan Lee |
| Week 2 | Maya Patel | Jordan Lee | Alex Chen |
| Week 3 | Jordan Lee | Alex Chen | Maya Patel |
| Week 4 | Alex Chen | Maya Patel | Jordan Lee |

## Responsibilities
### Primary On-Call
- First responder to all alerts
- Acknowledge PagerDuty within 15 minutes
- Lead incident response for SEV-1/2
- Update status page during incidents

### Secondary On-Call
- Backup to primary
- Join incident calls when paged
- Handle follow-up tasks after incidents

### Escalation Contact
- VP Engineering: eng-lead@nexusflow.internal
- CTO: cto@nexusflow.internal

## Handoff Procedure
1. Post handoff summary in #platform-oncall
2. Update PagerDuty schedule
3. Share any ongoing investigations
4. List pending alerts or issues

## Contact
Platform Team: platform@nexusflow.internal
""")

write_doc("eng/code_review_guidelines.md", """# Code Review Guidelines

## Review Checklist
### Functionality
- [ ] Code meets requirements
- [ ] Edge cases handled
- [ ] Error handling implemented
- [ ] Logging added where appropriate

### Testing
- [ ] Unit tests added for new code
- [ ] Integration tests updated
- [ ] All tests pass locally
- [ ] Test coverage maintained

### Style
- [ ] Follows PEP 8 / style guide
- [ ] Type hints on all public functions
- [ ] Docstrings in Google style
- [ ] No unused imports or variables

### Security
- [ ] No secrets in code
- [ ] Input validation present
- [ ] Authentication/authorization checked
- [ ] No SQL injection vulnerabilities

## Review Timeline
- PRs should be reviewed within 2 business days
- Authors should respond to feedback within 1 business day
- SEV-1 fixes are reviewed immediately

## Approval Requirements
- At least 1 approval from team members
- All CI checks must pass
- No unresolved conversations

## Contact
Engineering: eng@nexusflow.internal
""")

write_doc("eng/deployment_environments.md", """# Deployment Environments

## Environments Overview
| Environment | URL | Purpose | Access |
|-------------|-----|---------|--------|
| Development | http://dev.nexusflow.internal | Feature development | All engineers |
| Staging | http://staging.nexusflow.internal | Pre-production testing | All engineers |
| Production | https://app.nexusflow.internal | Live customer traffic | Authorized only |

## Environment Differences
### Development
- Latest code from feature branches
- Mock external services
- Sample data only
- Auto-deploys on push to develop

### Staging
- Release candidate code
- Real external service credentials (test mode)
- Anonymized production data
- Manual deployment from develop

### Production
- Stable release code
- Live external service credentials
- Real customer data
- Manual deployment with approval

## Promotion Path
Feature Branch → Develop → Staging → Production

## Contact
DevOps: devops@nexusflow.internal
""")

# Additional Product docs
write_doc("product/user_personas.md", """# User Personas

## Persona 1: Engineering Manager (Emma)
- **Role**: Manages a team of 8 software engineers
- **Goals**: Track team velocity, identify bottlenecks, report to leadership
- **Pain Points**: Manual status tracking, no visibility into blocked work
- **NexusFlow Use**: Automated workflow status dashboards, team performance reports

## Persona 2: DevOps Engineer (Carlos)
- **Role**: Maintains infrastructure and deployment pipelines
- **Goals**: Reduce downtime, automate repetitive tasks, respond to incidents quickly
- **Pain Points**: Manual incident response, fragmented monitoring tools
- **NexusFlow Use**: Incident response runbooks, automated remediation workflows

## Persona 3: Support Agent (Priya)
- **Role**: Handles customer support tickets
- **Goals**: Resolve tickets quickly, escalate when needed, maintain SLAs
- **Pain Points**: Switching between tools, lack of customer context
- **NexusFlow Use**: Ticket escalation workflows, customer data integration

## Persona 4: CTO (Sarah)
- **Role**: Oversees technology strategy
- **Goals**: Monitor system health, track costs, plan capacity
- **Pain Points**: No unified view of system metrics, slow reporting
- **NexusFlow Use**: Executive dashboards, capacity planning reports

## Contact
Product: product@nexusflow.internal
""")

write_doc("product/competitor_analysis.md", """# Competitor Analysis

## Direct Competitors
| Competitor | Strengths | Weaknesses | Our Advantage |
|------------|-----------|------------|---------------|
| Zapier | Easy setup, many integrations | Expensive at scale, cloud-only | Local deployment, cost-effective |
| Make (Integromat) | Visual builder, flexible | Complex pricing, learning curve | Simpler UI, transparent pricing |
| n8n | Self-hosted option, fair code | Smaller integration library | More integrations, better support |

## Indirect Competitors
- Custom Python scripts (cheap but hard to maintain)
- Enterprise ESB tools (expensive, over-engineered)
- Spreadsheet + manual processes (free but error-prone)

## Market Positioning
NexusFlow positions as:
- Self-hosted automation for security-conscious teams
- Transparent pricing with no hidden costs
- Local-first architecture for data sovereignty
- Developer-friendly with API-first design

## Contact
Product: product@nexusflow.internal
""")

# Additional HR docs
write_doc("hr/expense_policy.md", """# Expense Policy

## Eligible Expenses
| Category | Annual Limit | Approval Required |
|----------|-------------|-------------------|
| Professional Development | $500 | Manager |
| Office Equipment | $300 (one-time) | Manager |
| Meals (business) | $50/day | None |
| Travel | Actual cost | Director |

## Submission Process
1. Collect receipts (PDF or photo)
2. Submit expense report in Workday
3. Manager reviews and approves
4. Finance processes payment (5-7 business days)

## Non-Eligible Expenses
- Alcohol (except client dinners, max $25)
- Personal travel upgrades
- Entertainment (movies, games)
- Gifts over $100

## Contact
Finance: finance@nexusflow.internal
""")

write_doc("hr/performance_improvement_plan.md", """# Performance Improvement Plan (PIP)

## When a PIP is Used
A PIP is initiated when an employee's performance consistently falls below expectations (rating of 2 or below for two consecutive review cycles).

## PIP Structure
- **Duration**: 30, 60, or 90 days
- **Weekly check-ins**: With manager
- **Mid-point review**: At 50% of duration
- **Final review**: At end of PIP period

## Components
1. Specific performance gaps identified
2. Clear, measurable improvement goals
3. Support and resources provided
4. Consequences of not meeting goals

## Possible Outcomes
- Successful completion: Employee returns to regular review cycle
- Partial progress: PIP extended by 30 days
- No progress: Termination or role change

## Support Resources
- HR Business Partner: hr-bp@nexusflow.internal
- Manager coaching: Available upon request
- Training budget: Can be used for skill development

## Contact
HR: people@nexusflow.internal
""")

# Additional Security docs
write_doc("security/vulnerability_disclosure.md", """# Vulnerability Disclosure Policy

## Scope
In scope:
- nexusflow.internal domain and subdomains
- NexusFlow mobile apps
- NexusFlow API endpoints

Out of scope:
- Third-party services (AWS, Slack, GitHub)
- Social engineering
- Denial of service attacks
- Physical security testing

## Reporting
Submit vulnerabilities to: security@nexusflow.internal
PGP Key: Available at https://nexusflow.internal/security/pgp.asc

## Response Timeline
- Initial acknowledgment: Within 48 hours
- Status update: Every 7 days
- Resolution target: 90 days

## Recognition
- Public acknowledgment (with permission)
- Hall of Fame listing
- Swag package (NexusFlow stickers, t-shirt)

## Rules
- Do not access customer data
- Do not disrupt services
- Do not exploit vulnerabilities beyond proof of concept
- Report promptly and privately

## Contact
Security: security@nexusflow.internal
""")

write_doc("security/third_party_risk.md", """# Third-Party Risk Management

## Approved Vendors
| Vendor | Service | Data Access | Assessment Date |
|--------|---------|-------------|-----------------|
| AWS | Hosting | Infrastructure | 2026-01-15 |
| Slack | Communication | Metadata only | 2026-02-10 |
| GitHub | Code repository | Source code | 2026-01-20 |
| HuggingFace | AI models | Model downloads | 2026-03-01 |
| Stripe | Payments | Payment tokens | 2026-02-28 |

## Vendor Assessment
All new vendors must complete:
1. Security questionnaire
2. SOC 2 report review (if applicable)
3. Data processing agreement
4. Annual reassessment

## Offboarding
When a vendor relationship ends:
1. Revoke all access immediately
2. Request data deletion confirmation
3. Update vendor inventory
4. Document lessons learned

## Contact
Security: security@nexusflow.internal
Procurement: procurement@nexusflow.internal
""")

# Additional Support docs
write_doc("support/sla_definitions.md", """# Service Level Agreements

## Uptime Commitments
| Tier | Monthly Uptime | Credit if Below |
|------|---------------|-----------------|
| Free | None | None |
| Pro | 99.5% | 5% credit |
| Team | 99.9% | 10% credit |
| Enterprise | 99.99% | 25% credit |

## Uptime Calculation
- Measured monthly
- Excludes scheduled maintenance
- Excludes customer-caused downtime
- Excludes force majeure events

## Response Times
| Tier | P1 | P2 | P3 | P4 |
|------|----|----|----|----|
| Free | Best effort | Best effort | 4 hours | 1 business day |
| Pro | 1 hour | 4 hours | 8 hours | 2 business days |
| Team | 30 minutes | 2 hours | 4 hours | 1 business day |
| Enterprise | 15 minutes | 1 hour | 2 hours | 8 hours |

## Credits
Credits are applied to the next invoice. Customers must request credits within 30 days of the incident.

## Contact
Support: support@nexusflow.internal
""")

write_doc("support/knowledge_base.md", """# Customer Knowledge Base

## Most Viewed Articles
1. "Getting Started with NexusFlow" - 12,450 views
2. "How to Create Your First Workflow" - 8,920 views
3. "Troubleshooting Authentication Issues" - 6,540 views
4. "Integrating with Slack" - 5,230 views
5. "API Rate Limits Explained" - 4,890 views

## Article Categories
- Getting Started (15 articles)
- Workflows (22 articles)
- Integrations (18 articles)
- Troubleshooting (31 articles)
- API Reference (12 articles)
- Security (8 articles)

## Contributing
Support team members can:
- Create new articles
- Edit existing articles
- Flag outdated content
- Suggest new topics

Articles are reviewed by the Support Lead before publishing.

## Access
Internal: https://kb.nexusflow.internal
Customer: https://support.nexusflow.internal/kb

## Contact
Support Lead: tom@nexusflow.internal
""")

# Additional Operations docs
write_doc("ops/disaster_recovery.md", """# Disaster Recovery Plan

## Recovery Objectives
| Metric | Target |
|--------|--------|
| RTO (Recovery Time Objective) | 4 hours |
| RPO (Recovery Point Objective) | 1 hour |

## DR Scenarios
### Region Failure
1. Fail over to secondary region (EU-West-1)
2. Update DNS records
3. Notify customers via status page
4. Monitor for data consistency

### Database Corruption
1. Restore from latest backup
2. Point-in-time recovery if needed
3. Validate data integrity
4. Resume services

### ChromaDB Data Loss
1. Restore vector store from S3 backup
2. Re-ingest documents if backup unavailable
3. Verify search functionality

## Testing Schedule
- Tabletop exercise: Quarterly
- Failover test: Semi-annually
- Backup restore test: Monthly

## Contact
Platform Team: platform@nexusflow.internal
""")

write_doc("ops/maintenance_windows.md", """# Maintenance Windows

## Scheduled Maintenance
| Day | Time (UTC) | Duration | Services Affected |
|-----|-----------|----------|-------------------|
| First Sunday | 02:00-04:00 | 2 hours | ChromaDB, API |
| Third Wednesday | 01:00-02:00 | 1 hour | API Gateway |

## Maintenance Process
1. Announce 1 week in advance
2. Post in #releases and customer status page
3. Send email to Enterprise customers
4. Execute maintenance
5. Verify all services restored
6. Post completion notice

## Emergency Maintenance
May be performed without notice for:
- Security vulnerabilities
- Critical bugs
- Data integrity issues

Customers are notified as soon as possible after emergency maintenance.

## Contact
DevOps: devops@nexusflow.internal
""")

# Additional Integration docs
write_doc("integrations/webhook_docs.md", """# Webhook Integration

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
""")

print("\nDone! Generated 11 additional documents.")