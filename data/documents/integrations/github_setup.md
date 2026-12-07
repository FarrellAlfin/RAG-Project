# GitHub Integration Setup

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
