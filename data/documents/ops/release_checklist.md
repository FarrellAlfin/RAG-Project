# Production Release Checklist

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
