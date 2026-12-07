# Slack Integration Setup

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
