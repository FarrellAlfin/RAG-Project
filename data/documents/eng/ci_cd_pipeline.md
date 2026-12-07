# CI/CD Pipeline Documentation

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
