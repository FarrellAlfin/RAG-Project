# Deployment Environments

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
