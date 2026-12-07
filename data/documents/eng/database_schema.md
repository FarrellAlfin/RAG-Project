# Database Schema Reference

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
