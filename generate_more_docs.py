"""Generate 50+ additional mock markdown documents for RAG testing."""
from pathlib import Path

docs_dir = Path("data/documents")
docs_dir.mkdir(parents=True, exist_ok=True)

def write_doc(rel_path, content):
    full_path = docs_dir / rel_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Wrote {rel_path}")

# --- Engineering / Platform ---
write_doc("eng/ci_cd_pipeline.md", """# CI/CD Pipeline Documentation

## Overview
NexusFlow uses GitHub Actions for continuous integration and deployment. All code changes go through automated testing before reaching production.

## Pipeline Stages
1. **Lint**: Run ruff and mypy on all Python changes
2. **Test**: Execute unit and integration test suite
3. **Build**: Create Docker images for backend and frontend services
4. **Security Scan**: Run Snyk and Trivy vulnerability scans
5. **Deploy to Staging**: Automatic deploy on merge to `develop`
6. **Deploy to Production**: Manual approval required for `main` branch

## Deployment Commands
```bash
# Deploy to staging
gh workflow run deploy.yml -f environment=staging

# Deploy to production (requires admin approval)
gh workflow run deploy.yml -f environment=production

# Rollback
gh workflow run rollback.yml -f version=previous
```

## Rollback Procedure
If a production deployment causes issues:
1. Go to GitHub Actions → Deploy workflow
2. Click "Re-run jobs" → "Re-run failed jobs"
3. Or manually trigger the rollback workflow with the previous version tag

## Contacts
- Platform Team: platform@nexusflow.internal
- On-call engineer: #platform-oncall on Slack
""")

write_doc("eng/database_schema.md", """# Database Schema Reference

## Core Tables

### users
| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| email | VARCHAR(255) | Unique user email |
| role | VARCHAR(50) | user, admin, or viewer |
| created_at | TIMESTAMP | Account creation time |
| last_login | TIMESTAMP | Last successful login |

### workflows
| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| name | VARCHAR(255) | Workflow name |
| owner_id | UUID | References users.id |
| status | VARCHAR(50) | active, paused, or archived |
| created_at | TIMESTAMP | Creation time |

### workflow_runs
| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| workflow_id | UUID | References workflows.id |
| status | VARCHAR(50) | success, failed, running |
| started_at | TIMESTAMP | Run start time |
| completed_at | TIMESTAMP | Run end time |

## Indexes
- `idx_workflows_owner` on workflows(owner_id)
- `idx_workflow_runs_workflow` on workflow_runs(workflow_id)
- `idx_workflow_runs_status` on workflow_runs(status)

## Connection String
`postgresql://nexusflow:password@localhost:5432/nexusflow_db`
""")

write_doc("eng/api_rate_limits.md", """# API Rate Limits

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
""")

write_doc("eng/monitoring_dashboards.md", """# Monitoring and Observability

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
""")

write_doc("eng/incident_response_runbook.md", """# Incident Response Runbook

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
""")

write_doc("eng/architecture_decisions.md", """# Architecture Decision Records (ADR)

## ADR-001: Use ChromaDB for Vector Storage
**Date**: 2024-01-15
**Status**: Accepted

### Context
We needed a local vector database for our RAG system that could run on developer laptops without cloud dependencies.

### Decision
Selected ChromaDB over Pinecone, Weaviate, and Milvus because:
- Serverless, no infrastructure to manage
- Python-native with LangChain integration
- Persists to local disk
- Zero configuration for local development

### Consequences
- Limited horizontal scaling compared to distributed vector DBs
- Single-node writes only
- Good enough for our current scale (thousands of documents)

## ADR-002: Use BAAI/bge-small-en-v1.5 for Embeddings
**Date**: 2024-01-20
**Status**: Accepted

### Context
We needed an embedding model that runs locally on CPU with good retrieval performance.

### Decision
Selected BAAI/bge-small-en-v1.5 (~33 MB) because:
- Strong MTEB retrieval scores
- Small enough for CPU inference
- Designed for semantic search
- No API key required

### Consequences
- Larger context windows may need chunking strategies
- CPU inference is slower than GPU but acceptable for our volume
""")

write_doc("eng/service_dependencies.md", """# Service Dependencies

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
""")

# --- Product ---
write_doc("product/roadmap_q3_2026.md", """# Product Roadmap Q3 2026

## Theme: Enterprise-Grade Reliability

## Key Initiatives
1. **SOC 2 Type II Certification** - Security audit and compliance
2. **Multi-region Deployment** - Deploy to EU and APAC regions
3. **Advanced RAG Features** - Re-ranking, hybrid search, document reranking
4. **Mobile App** - Native iOS and Android apps for workflow monitoring

## Release Timeline
| Release | Date | Features |
|---------|------|----------|
| v2.1.0 | July 2026 | RAG re-ranking, improved chunking |
| v2.2.0 | August 2026 | SOC 2 compliance, audit logs |
| v2.3.0 | September 2026 | Multi-region deployment, mobile beta |

## Success Metrics
- 99.9% uptime
- <200ms API p99 latency
- <5% churn rate
- 50+ enterprise customers

## Stakeholders
- Product Lead: sarah@nexusflow.internal
- Engineering: eng-lead@nexusflow.internal
- Design: design@nexusflow.internal
""")

write_doc("product/feature_requests.md", """# Feature Request Backlog

## Top Requested Features
| # | Feature | Requested By | Votes | Status |
|---|---------|--------------|-------|--------|
| 1 | Scheduled report emailing | Customer Success | 47 | Planned |
| 2 | Dark mode UI | Design Team | 38 | In Progress |
| 3 | API webhook retries | Engineering | 32 | Backlog |
| 4 | Document version history | Product | 29 | Backlog |
| 5 | Slack slash commands | Support | 25 | Under Review |

## Recently Shipped
- Local RAG module (v2.0.0)
- Workflow version history (v1.8.0)
- Slack notifications (v1.7.0)

## How to Submit
Feature requests can be submitted through:
- Internal: product@nexusflow.internal
- Customer portal: https://portal.nexusflow.internal/features
- Slack: #feature-requests
""")

write_doc("product/pricing_tiers.md", """# NexusFlow Pricing Tiers

## Free Tier
- 5 workflows
- 100 runs per month
- Community support
- Local deployment only

## Pro Tier ($29/month)
- 50 workflows
- 10,000 runs per month
- Email support
- Local + Docker deployment
- API access

## Team Tier ($99/month)
- Unlimited workflows
- 50,000 runs per month
- Priority email support
- Slack integration
- SSO (SAML/OIDC)
- Audit logs

## Enterprise (Custom)
- Unlimited everything
- 24/7 phone support
- Dedicated account manager
- On-premise deployment
- Custom SLAs
- SOC 2 Type II

## Billing
All plans billed annually with 2 months free. Monthly billing available with 10% surcharge.

Contact: sales@nexusflow.internal
""")

# --- HR / People ---
write_doc("hr/benefits_guide.md", """# Employee Benefits Guide

## Health Insurance
- Medical: 100% employee premium covered
- Dental: 80% covered
- Vision: 100% covered
- Provider: Aetna PPO

## Retirement
- 401(k) with 4% company match
- Vesting: Immediate

## Time Off
- PTO: 20 days per year (accrues monthly)
- Sick leave: 10 days per year
- Parental leave: 12 weeks paid
- Holidays: 11 company holidays

## Professional Development
- $500 annual allowance for courses, books, conferences
- Requires manager approval
- Submit expense through Workday

## Wellness
- Gym reimbursement: up to $50/month
- Mental health: 8 free therapy sessions through Lyra

## Contact
HR: people@nexusflow.internal
Benefits portal: https://workday.nexusflow.internal
""")

write_doc("hr/performance_review_process.md", """# Performance Review Process

## Review Cycle
- **Mid-year**: June 1-15 (check-in, no rating)
- **Year-end**: November 1-15 (full review with rating)

## Rating Scale
| Rating | Definition |
|--------|------------|
| 5 | Exceptional - consistently exceeds expectations |
| 4 | Exceeds - regularly meets and sometimes exceeds |
| 3 | Meets - consistently meets expectations |
| 2 | Below - sometimes misses expectations |
| 1 | Unsatisfactory - consistently misses expectations |

## Process
1. Employee self-assessment (due Nov 1)
2. Manager review (due Nov 8)
3. Calibration meeting (Nov 10-12)
4. Review meeting with employee (Nov 13-15)
5. Goals set for next cycle (by Nov 30)

## Promotion Criteria
- Consistently rated 4+ for two consecutive cycles
- Demonstrates scope beyond current level
- Peer and cross-functional feedback
- Manager and director approval

## Contact
HR Business Partner: hr-bp@nexusflow.internal
""")

write_doc("hr/code_of_conduct.md", """# NexusFlow Code of Conduct

## Our Pledge
We are committed to providing a welcoming and inclusive environment for all employees, contractors, and visitors.

## Expected Behavior
- Use welcoming and inclusive language
- Respect differing viewpoints and experiences
- Accept constructive criticism gracefully
- Focus on what is best for the team and customers
- Show empathy towards others

## Unacceptable Behavior
- Harassment, discrimination, or hate speech
- Trolling, insulting, or derogatory comments
- Public or private harassment
- Publishing others' private information without consent
- Other conduct inappropriate in a professional setting

## Reporting
Report violations to:
- HR: people@nexusflow.internal
- Anonymous: ethics@nexusflow.internal
- Slack DM to @people-team

All reports are confidential and will be investigated promptly.

## Consequences
Violations may result in warnings, mandatory training, suspension, or termination depending on severity.
""")

write_doc("hr/remote_work_policy.md", """# Remote Work Policy

## Eligibility
All full-time employees are eligible for remote work after completing 90 days of employment.

## Expectations
- Core collaboration hours: 10:00-15:00 UTC
- Attend all-hands meetings (bi-weekly, Wednesdays 11:00 UTC)
- Respond to Slack messages within 4 hours during work hours
- Maintain a dedicated, ergonomic workspace

## Equipment
NexusFlow provides:
- Laptop (MacBook Pro or Dell XPS)
- Monitor (up to $300 reimbursement)
- Desk chair (up to $200 reimbursement)
- Internet stipend: $50/month

## Travel
Employees may be required to travel for:
- Quarterly team offsites (2-3 days)
- Annual company retreat (5 days)
- Customer meetings (as needed)

Travel expenses are reimbursed per the expense policy.

## Contact
People Operations: people-ops@nexusflow.internal
""")

# --- Security / Compliance ---
write_doc("security/data_encryption.md", """# Data Encryption Standards

## Encryption at Rest
All data at rest is encrypted using AES-256:
- PostgreSQL: Transparent Data Encryption (TDE)
- ChromaDB: Disk-level encryption via LUKS
- S3 backups: SSE-S3 encryption
- Backups: Encrypted with customer-managed keys

## Encryption in Transit
All traffic is encrypted using TLS 1.2 or higher:
- API traffic: TLS 1.3 with HSTS
- Internal service communication: mTLS
- Database connections: TLS enforced
- Webhook deliveries: HTTPS only

## Key Management
- Encryption keys managed through AWS KMS
- Key rotation: Every 90 days
- Access to keys: Restricted to Security team
- Audit logs: All key access logged

## Password Storage
User passwords are hashed using bcrypt with cost factor 12.

## Contact
Security: security@nexusflow.internal
""")

write_doc("security/incident_classification.md", """# Security Incident Classification

## Classification Levels
| Level | Examples | Response Team | Notification |
|-------|----------|---------------|--------------|
| Critical | Data breach, ransomware | Security + Engineering | Immediate (within 1 hour) |
| High | Unauthorized access attempt | Security | Within 4 hours |
| Medium | Policy violation, misconfiguration | Security | Within 24 hours |
| Low | Failed login attempts, minor policy | Security | Weekly summary |

## Reporting
Report security incidents to:
- security@nexusflow.internal
- Slack: #security-alerts (critical only)
- Phone: +1-555-0100 (24/7 for critical)

## Data Breach Notification
If customer data is affected:
1. Contain the breach within 4 hours
2. Assess scope within 24 hours
3. Notify affected customers within 72 hours
4. File regulatory notifications as required

## Evidence Preservation
- Do not delete logs or systems involved
- Create forensic images of affected systems
- Document all actions taken
- Preserve chain of custody for evidence
""")

write_doc("security/access_control_policy.md", """# Access Control Policy

## Principle of Least Privilege
All users and services are granted the minimum access necessary to perform their functions.

## Access Levels
| Level | Description | Examples |
|-------|-------------|----------|
| Admin | Full system access | Platform engineers, security |
| Developer | Code and deployment access | Software engineers |
| Viewer | Read-only access | Product, support, stakeholders |
| Customer | Own data only | End users |

## Access Reviews
- Quarterly review of all privileged access
- Immediate revocation upon employee termination
- Monthly audit of access logs
- Quarterly certification by managers

## Multi-Factor Authentication
MFA is required for:
- All production systems
- All admin accounts
- All remote access
- All customer data access

Supported MFA methods: TOTP (Authy, Google Authenticator), WebAuthn (YubiKey)

## Contact
Security: security@nexusflow.internal
""")

# --- Customer Support ---
write_doc("support/ticket_priorities.md", """# Support Ticket Priorities

## Priority Levels
| Priority | Definition | Response Time | Resolution Time |
|----------|------------|---------------|-----------------|
| P1 | Production down, no workaround | 15 minutes | 4 hours |
| P2 | Major feature broken, workaround exists | 1 hour | 1 business day |
| P3 | Minor bug, no impact on core function | 4 hours | 3 business days |
| P4 | Cosmetic issue, question | 1 business day | 5 business days |

## SLA by Tier
| Tier | P1 Response | P2 Response | Uptime Guarantee |
|------|-------------|-------------|------------------|
| Free | Best effort | Best effort | None |
| Pro | 1 hour | 4 hours | 99.5% |
| Team | 30 minutes | 2 hours | 99.9% |
| Enterprise | 15 minutes | 1 hour | 99.99% |

## Escalation
P1 and P2 tickets are automatically escalated after:
- P1: 30 minutes without acknowledgment
- P2: 2 hours without acknowledgment

Escalation path: Support Lead → Engineering Manager → VP Engineering

## Contact
Support: support@nexusflow.internal
Customer portal: https://support.nexusflow.internal
""")

write_doc("support/common_issues.md", """# Common Customer Issues

## Issue: Workflow not triggering
**Symptoms**: Scheduled workflow does not run at expected time
**Common Causes**:
- Cron expression syntax error
- Workflow paused or disabled
- Worker service down
- Timezone mismatch

**Resolution**:
1. Check workflow status in dashboard
2. Verify cron expression: `crontab -l`
3. Check worker logs: `docker compose logs worker`
4. Resume workflow if paused

## Issue: Embedding model not loading
**Symptoms**: Search returns no results, error in logs
**Common Causes**:
- Model not downloaded (first run requires internet)
- Insufficient disk space (< 1 GB available)
- TRANSFORMERS_OFFLINE set without cached model

**Resolution**:
1. Check disk space: `df -h`
2. Verify model cache: `ls ~/.cache/huggingface/hub`
3. Download model: `python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('BAAI/bge-small-en-v1.5')"`

## Issue: Slow search results
**Symptoms**: Semantic search takes > 5 seconds
**Common Causes**:
- Large document collection (> 10k chunks)
- Low k value returning too few results
- Embedding model on CPU (no GPU)

**Resolution**:
1. Increase k value in search query
2. Consider adding GPU for embedding inference
3. Archive old or unused documents

## Contact
Support: support@nexusflow.internal
""")

write_doc("support/escalation_matrix.md", """# Support Escalation Matrix

## Tier 1 Support (Frontline)
Handles: How-to questions, basic troubleshooting, password resets
Tools: Zendesk, knowledge base, common issues doc
Escalate to Tier 2 after: 4 hours or if root cause unknown

## Tier 2 Support (Technical)
Handles: API issues, integration problems, configuration errors
Tools: Logs, database queries, staging environment
Escalate to Tier 3 after: 1 business day or if bug suspected

## Tier 3 Support (Engineering)
Handles: Product bugs, infrastructure issues, security incidents
Tools: Production access, codebase, monitoring
Escalate to Management after: 2 business days or SEV-1/2

## Management Escalation
- VP of Engineering: eng-lead@nexusflow.internal
- CTO: cto@nexusflow.internal
- CEO: ceo@nexusflow.internal

## After-Hours Support
Enterprise customers have 24/7 phone support: +1-555-0199
All other tiers: Email support, next business day response
""")

# --- Onboarding / Training ---
write_doc("onboarding/dev_environment_setup.md", """# Developer Environment Setup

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
""")

write_doc("onboarding/first_pr_merge.md", """# Your First Pull Request

## Prerequisites
- Development environment set up
- Access to GitHub repository
- Slack access to #code-review

## Process
1. Create a feature branch: `git checkout -b feature/your-feature-name`
2. Write code following our style guide
3. Add tests for new functionality
4. Update documentation if needed
5. Run tests: `python -m pytest tests/`
6. Commit and push: `git push origin feature/your-feature-name`
7. Open a pull request on GitHub
8. Request review from your squad lead

## PR Checklist
- [ ] Tests pass locally
- [ ] Code follows style guide (ruff, mypy)
- [ ] Documentation updated
- [ ] CHANGELOG.md updated
- [ ] Reviewers assigned

## Review Process
1. Automated checks run (CI/CD)
2. Peer review (1-2 reviewers)
3. Address feedback
4. Squash merge upon approval
5. Branch deleted automatically

## Tips
- Keep PRs small (under 400 lines if possible)
- Write clear PR descriptions
- Link to related issues
- Ask questions early if stuck

## Support
Engineering Manager: eng-mgr@nexusflow.internal
Slack: #code-review
""")

write_doc("onboarding/team_structure.md", """# NexusFlow Team Structure

## Engineering
| Team | Focus | Lead | Slack |
|------|-------|------|-------|
| Platform | Infrastructure, CI/CD, dev tools | alex@nexusflow.internal | #platform |
| AI | RAG pipeline, embeddings, ML | maya@nexusflow.internal | #ai-team |
| Product | Customer-facing features | jordan@nexusflow.internal | #product |
| Security | Compliance, access control, incidents | riley@nexusflow.internal | #security |

## Product
| Role | Name | Email | Slack |
|------|------|-------|-------|
| VP Product | Sarah Chen | sarah@nexusflow.internal | #product-lead |
| Product Manager | Marcus Rivera | marcus@nexusflow.internal | #product-pm |
| Designer | Elena Kovacs | elena@nexusflow.internal | #design |

## Go-to-Market
| Role | Name | Email | Slack |
|------|------|-------|-------|
| Head of Sales | David Park | david@nexusflow.internal | #sales |
| Customer Success | Lisa Wong | lisa@nexusflow.internal | #cs |
| Support Lead | Tom Brady | tom@nexusflow.internal | #support-lead |

## All-Hands
Bi-weekly on Wednesdays at 11:00 UTC. Calendar invite sent automatically.

## Contact
People Ops: people-ops@nexusflow.internal
""")

# --- Operations ---
write_doc("ops/chroma_backup_procedure.md", """# ChromaDB Backup Procedure

## Backup Schedule
- Full backup: Daily at 02:00 UTC
- Incremental: Every 6 hours
- Retention: 30 days

## Backup Location
- Primary: S3 bucket `nexusflow-backups-chroma`
- Secondary: Local disk `/backups/chroma/`

## Manual Backup
```bash
# Create backup
docker compose exec chroma /bin/bash -c "chroma backup --output /data/backup"

# Upload to S3
aws s3 cp /data/backup s3://nexusflow-backups-chroma/$(date +%Y%m%d)/
```

## Restore Procedure
1. Stop ChromaDB: `docker compose stop chroma`
2. Download backup from S3
3. Replace data in `./chroma_data/`
4. Start ChromaDB: `docker compose start chroma`
5. Verify: `curl http://localhost:8000/api/v1/heartbeat`

## Testing
Restore tests are run monthly on the first Sunday. Results posted to #platform-alerts.

## Contact
Platform Team: platform@nexusflow.internal
""")

write_doc("ops/release_checklist.md", """# Production Release Checklist

## Pre-Release
- [ ] All tests pass on `main` branch
- [ ] Staging deployment successful
- [ ] Security scan passed (no critical vulnerabilities)
- [ ] Performance regression check completed
- [ ] Documentation updated
- [ ] Changelog drafted
- [ ] Support team notified

## Release Day
- [ ] Create release branch from `main`
- [ ] Tag version: `git tag vX.Y.Z`
- [ ] Deploy to production (manual approval)
- [ ] Verify health check: `curl http://localhost:8000/health`
- [ ] Monitor error rates for 30 minutes
- [ ] Announce in #releases Slack channel
- [ ] Update customer status page

## Post-Release
- [ ] Monitor metrics for 24 hours
- [ ] Collect customer feedback
- [ ] Close release-related tickets
- [ ] Update internal documentation

## Rollback Criteria
Rollback if any of the following occur:
- Error rate > 5% for 10 minutes
- p99 latency > 2 seconds for 15 minutes
- Critical feature broken
- Data integrity issue suspected

## Contact
Release Manager: releases@nexusflow.internal
""")

write_doc("ops/capacity_planning.md", """# Capacity Planning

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
""")

# --- Architecture ---
write_doc("architecture/system_overview.md", """# NexusFlow System Overview

## High-Level Architecture
Client -> API Gateway -> Services -> Database/Vector Store

## Components
### API Gateway
- Authentication and authorization
- Rate limiting
- Request routing
- SSL termination

### Workflow Engine
- Cron-based scheduling
- Step execution
- Retry logic
- Dead letter queues

### RAG Module
- Document ingestion
- Text chunking (RecursiveCharacterTextSplitter)
- Embedding generation (bge-small-en-v1.5)
- Vector storage (ChromaDB)
- Semantic search

## Data Flow
1. User creates workflow via API
2. Workflow stored in PostgreSQL
3. Trigger fires (cron/webhook)
4. Engine executes steps
5. Results stored and notifications sent

## Contact
Platform Team: platform@nexusflow.internal
""")

write_doc("architecture/data_flow_diagram.md", """# Data Flow Diagrams

## Document Ingestion Flow
User uploads .md file
→ Ingestion API (POST /ingest/documents)
→ DirectoryLoader reads files
→ RecursiveCharacterTextSplitter (chunk_size=500, overlap=50)
→ HuggingFaceEmbeddings (BAAI/bge-small-en-v1.5)
→ ChromaDB (persistent storage)
→ Vector indexed for search

## Query Flow
User asks question
→ RAG Chain
  → Retrieve (ChromaDB similarity_search)
    Returns top-k chunks with scores
  → Build prompt with context
  → Generate (Ollama llama3.2:3b)
    Returns answer with citations

## Error Handling
- ChromaDB unavailable: Return cached results or empty with warning
- Ollama unavailable: Fall back to extractive answer
- Embedding model missing: Download automatically on first use
- No relevant chunks: Return "I don't know" response

## Contact
AI Team: ai-team@nexusflow.internal
""")

# --- Release Notes ---
write_doc("releases/v2_0_0.md", """# Release Notes v2.0.0

## Release Date
June 15, 2026

## Major Features
### Local RAG Module
- Built-in document retrieval powered by ChromaDB
- BAAI/bge-small-en-v1.5 embeddings (runs on CPU)
- RecursiveCharacterTextSplitter for intelligent chunking
- Semantic search with source citations

### Workflow Version History
- View previous versions of any workflow
- Compare changes between versions
- Rollback to previous version with one click

### Slack Notifications
- Receive workflow status updates in Slack
- Customizable notification channels
- Mention-specific users in alerts

## Improvements
- 40% faster workflow execution
- Improved error messages for failed runs
- Dark mode toggle in settings
- Mobile-responsive dashboard

## Bug Fixes
- Fixed workflow retry logic for transient errors
- Fixed ChromaDB connection timeout on startup
- Fixed API rate limit headers missing on some endpoints

## Breaking Changes
- None

## Upgrade Instructions
```bash
docker compose pull
docker compose up -d
python manage.py migrate
```

## Contact
Product Team: product@nexusflow.internal
""")

write_doc("releases/v2_1_0_beta.md", """# Release Notes v2.1.0 (Beta)

## Release Date
July 10, 2026

## New Features
### RAG Re-ranking
- Cross-encoder re-ranking for improved search relevance
- Configurable re-ranking model
- 25% improvement in retrieval quality (internal testing)

### Hybrid Search
- Combine vector search with BM25 keyword search
- Better results for exact phrase matching
- Configurable weights for vector vs keyword

### Document Chunking Strategies
- Recursive character splitting (default)
- Sentence-based splitting
- Paragraph-based splitting
- Custom separators per document type

## Improvements
- Faster embedding inference (quantized model)
- Improved ChromaDB query performance
- Better error messages for failed ingestion

## Known Issues
- Re-ranking adds ~200ms latency per query
- Hybrid search not yet available in local-only mode
- Document reranking requires additional RAM (512MB+)

## Feedback
Send feedback to: ai-team@nexusflow.internal
Slack: #ai-feedback
""")

# --- Compliance ---
write_doc("compliance/gdpr_policy.md", """# GDPR Compliance Policy

## Data Subject Rights
| Right | Description | How to Exercise |
|-------|-------------|-----------------|
| Access | Request copy of your data | privacy@nexusflow.internal |
| Rectification | Correct inaccurate data | privacy@nexusflow.internal |
| Erasure | Request deletion of your data | privacy@nexusflow.internal |
| Portability | Export your data | privacy@nexusflow.internal |
| Objection | Object to processing | privacy@nexusflow.internal |

## Data Retention
| Data Type | Retention Period |
|-----------|-----------------|
| User accounts | Active + 90 days after deletion |
| Workflow logs | 1 year |
| Search queries | 30 days (anonymized) |
| Support tickets | 2 years |
| Audit logs | 7 years |

## Data Processing
- Data processed in: US-East-1, EU-West-1
- Subprocessors: AWS, HuggingFace (model download only)
- Data transfer: Standard Contractual Clauses for EU data

## Breach Notification
Supervisory authority notified within 72 hours of breach discovery. Affected users notified without undue delay.

## Contact
DPO: dpo@nexusflow.internal
Privacy: privacy@nexusflow.internal
""")

write_doc("compliance/soc2_controls.md", """# SOC 2 Type II Controls

## Security
- CC6.1: Logical access controls (MFA, RBAC)
- CC6.2: Network security (firewalls, VPC)
- CC6.3: Encryption (TLS 1.3, AES-256)
- CC6.4: Authentication (SSO, password policy)

## Availability
- A1.1: Capacity monitoring (CPU, memory, disk)
- A1.2: Incident response (runbook, escalation)
- A1.3: Backup and recovery (tested monthly)

## Confidentiality
- C1.1: Data classification (public, internal, confidential)
- C1.2: Access reviews (quarterly)
- C1.3: Non-disclosure agreements (all employees)

## Audit Evidence
- Access logs: Retained for 1 year
- Change management: All changes ticketed
- Incident response: All incidents documented
- Vendor management: Annual vendor assessments

## Audit Period
January 1, 2026 - December 31, 2026
Auditor: Deloitte LLP

## Contact
Compliance: compliance@nexusflow.internal
Security: security@nexusflow.internal
""")

# --- Miscellaneous ---
write_doc("misc/style_guide.md", """# NexusFlow Code Style Guide

## Python
- Follow PEP 8
- Line length: 88 characters (black default)
- Type hints required for all public functions
- Docstrings: Google style
- Linter: ruff
- Type checker: mypy (strict mode)

## Example
```python
def process_workflow(workflow_id: UUID) -> WorkflowResult:
    '''Process a workflow and return the result.'''
    ...
```

## Commit Messages
- Use conventional commits: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`
- Imperative mood: "Add feature" not "Added feature"
- Max 50 characters for subject line
- Reference issue numbers: `Closes #123`

## Documentation
- All public APIs must be documented
- Keep docs in `/docs` folder
- Update docs with every user-facing change

## Contact
Engineering: eng@nexusflow.internal
""")

write_doc("misc/glossary.md", """# NexusFlow Glossary

## Terms
| Term | Definition |
|------|------------|
| RAG | Retrieval-Augmented Generation - AI technique for answering questions from documents |
| Embedding | Vector representation of text for semantic search |
| Chunk | A piece of text created by splitting a document |
| Vector DB | Database optimized for storing and searching embeddings |
| Workflow | Automated sequence of steps triggered by events |
| Cron | Time-based job scheduler |
| Webhook | HTTP callback triggered by external events |
| PR | Pull Request - proposed code changes |
| SEV | Severity level for incidents |
| SLA | Service Level Agreement |
| SLO | Service Level Objective |
| SSO | Single Sign-On |
| MFA | Multi-Factor Authentication |
| RBAC | Role-Based Access Control |
| PII | Personally Identifiable Information |
| SOC 2 | Security auditing standard |
| GDPR | General Data Protection Regulation |

## Acronyms
- API: Application Programming Interface
- CLI: Command Line Interface
- CI/CD: Continuous Integration / Continuous Deployment
- UI/UX: User Interface / User Experience
- SaaS: Software as a Service
- SDK: Software Development Kit

## Contact
Documentation: docs@nexusflow.internal
""")

write_doc("misc/faq_engineering.md", """# Engineering FAQ

## Q: What programming languages do you use?
**A**: Primarily Python for backend, TypeScript for frontend. Shell scripts for automation.

## Q: How are deployments done?
**A**: All deployments go through GitHub Actions. Production requires manual approval.

## Q: What database do you use?
**A**: PostgreSQL 15 for application data, ChromaDB for vector embeddings.

## Q: Do you use AI/ML?
**A**: Yes! Our RAG system uses BAAI/bge-small-en-v1.5 embeddings and local LLMs via Ollama.

## Q: How do I get access to production?
**A**: Request access through your manager. Approved by Security team. MFA required.

## Q: What's the on-call rotation?
**A**: Primary and secondary on-call rotate weekly. Platform team handles infrastructure, AI team handles RAG issues.

## Q: How do I report a bug?
**A**: Create an issue in GitHub with labels: bug, priority, component.

## Q: Where is documentation?
**A**: Internal wiki: https://wiki.nexusflow.internal. API docs: http://localhost:8000/docs.

## Contact
Engineering: eng@nexusflow.internal
""")

# --- Training ---
write_doc("training/rag_basics.md", """# RAG Basics Training

## What is RAG?
RAG (Retrieval-Augmented Generation) combines information retrieval with text generation. Instead of relying solely on the model's training data, RAG retrieves relevant documents from a knowledge base and uses them as context for answering questions.

## How NexusFlow RAG Works
1. **Ingest**: Documents are loaded and split into chunks
2. **Embed**: Each chunk is converted to a vector using bge-small-en-v1.5
3. **Store**: Vectors are stored in ChromaDB with metadata
4. **Retrieve**: User query is embedded and compared to stored vectors
5. **Generate**: Top chunks are passed to an LLM with the user's question

## Chunking Strategy
We use RecursiveCharacterTextSplitter which tries to split on:
1. Paragraphs (\n\n)
2. Lines (\n)
3. Sentences (. )
4. Words ( )
5. Characters

Configuration: chunk_size=500, overlap=50

## Embedding Model
- Model: BAAI/bge-small-en-v1.5
- Size: ~33 MB
- Dimension: 384
- Device: CPU
- Normalization: L2-normalized for cosine similarity

## Vector Database
- Database: ChromaDB
- Collection: nexusflow_docs
- Similarity: Cosine
- Persistence: Local disk

## Best Practices
- Keep documents focused on single topics
- Use clear headings for better chunk boundaries
- Update documents when processes change
- Test search queries after adding new documents

## Contact
AI Team: ai-team@nexusflow.internal
Training: training@nexusflow.internal
""")

write_doc("training/security_awareness.md", """# Security Awareness Training

## Phishing
- Check sender email addresses carefully
- Don't click suspicious links
- Report phishing to security@nexusflow.internal
- Never share passwords via email

## Password Security
- Use unique passwords for each service
- Enable MFA on all accounts
- Use a password manager (1Password, Bitwarden)
- Never write passwords down

## Data Handling
- Classify data before sharing
- Encrypt sensitive files
- Don't send PII via email without encryption
- Delete data when no longer needed

## Device Security
- Lock screen when away from computer
- Keep software updated
- Use company-approved devices only
- Report lost devices immediately

## Incident Response
If you suspect a security incident:
1. Don't panic
2. Don't try to fix it yourself
3. Contact security@nexusflow.internal immediately
4. Document what you observed

## Training Completion
All employees must complete security awareness training annually. Deadline: December 31.

## Contact
Security: security@nexusflow.internal
""")

# --- Integrations ---
write_doc("integrations/slack_setup.md", """# Slack Integration Setup

## Prerequisites
- Slack workspace admin access
- NexusFlow API key
- Slack app created in your workspace

## Installation
1. Go to https://api.slack.com/apps
2. Create new app: "NexusFlow"
3. Enable Event Subscriptions
4. Subscribe to: `message.channels`, `app_mention`
5. Install app to workspace
6. Copy Bot Token and Signing Secret

## NexusFlow Configuration
Add to `.env`:
```env
SLACK_BOT_TOKEN=xoxb-your-token
SLACK_SIGNING_SECRET=your-secret
SLACK_CHANNEL=#alerts
```

## Features
- Workflow completion notifications
- Error alerts
- Scheduled report delivery
- Slack slash commands: `/nexusflow status`, `/nexusflow workflows`

## Troubleshooting
- Not receiving messages: Check channel permissions
- Duplicate messages: Check for multiple app installations
- Command not recognized: Reinstall app with correct scopes

## Contact
Integrations: integrations@nexusflow.internal
""")

write_doc("integrations/github_setup.md", """# GitHub Integration Setup

## Prerequisites
- GitHub organization admin access
- NexusFlow GitHub App

## Installation
1. Go to NexusFlow Settings → Integrations → GitHub
2. Click "Connect GitHub"
3. Authorize NexusFlow GitHub App
4. Select repositories to sync
5. Configure webhook events

## Synced Data
- Pull requests (status, comments)
- Issues (creation, updates, closure)
- Commits (author, message, SHA)
- Releases (tag, notes, date)

## Webhook Events
- `pull_request`: opened, closed, reopened
- `issues`: opened, closed, edited
- `push`: new commits
- `release`: published

## Authentication
OAuth App flow:
1. User clicks "Connect GitHub"
2. Redirected to GitHub authorization
3. User grants permissions
4. Access token stored securely

## Troubleshooting
- Webhooks not firing: Verify webhook URL is public
- Missing data: Check repository permissions
- Auth errors: Re-authorize the GitHub App

## Contact
Integrations: integrations@nexusflow.internal
""")

print("\nDone! All documents generated.")