# Slack Integration Setup

Connect HeliaCoreNexus to Slack so your team can interact with AI agents directly from Slack channels.

## Prerequisites

- A Slack workspace with admin access
- HeliaCoreNexus running (local or deployed)
- Public URL (for webhook delivery)

## Step 1: Create a Slack App

1. Go to [api.slack.com/apps](https://api.slack.com/apps)
2. Click **Create New App** → **From scratch**
3. Name: `HeliaCoreNexus` (or your preferred name)
4. Select your workspace

## Step 2: Configure Bot Permissions

Navigate to **OAuth & Permissions** and add these **Bot Token Scopes**:

| Scope | Purpose |
|-------|---------|
| `chat:write` | Send messages |
| `app_mentions:read` | Respond to @mentions |
| `channels:read` | Read channel info |
| `im:read` | Read DMs |
| `im:write` | Send DMs |
| `users:read` | Get user info |

## Step 3: Enable Events API

Navigate to **Event Subscriptions**:

1. Toggle **Enable Events** → On
2. Set **Request URL**: `https://agents.heliacore.com/v1/channels/slack/webhook`
3. Subscribe to bot events:
   - `app_mention`
   - `message.im`

## Step 4: Get Credentials

From your Slack app settings, note:

- **Bot User OAuth Token** (`xoxb-...`) — OAuth & Permissions page
- **Signing Secret** — Basic Information page

## Step 5: Configure HeliaCoreNexus

```bash
# Via CLI
heliacore channel add slack \
  --token xoxb-YOUR-BOT-TOKEN \
  --signing-secret YOUR-SIGNING-SECRET

# Or via environment variables
export HELIACORE_CHANNELS_ENABLED=true
export HELIACORE_SLACK_BOT_TOKEN=xoxb-...
export HELIACORE_SLACK_SIGNING_SECRET=...
```

## Step 6: Test

In any Slack channel where the bot is invited:

```
@HeliaCoreNexus What is the status of order #12345?
```

The bot should respond with a formatted Block Kit message from your agents.

## Troubleshooting

| Issue | Solution |
|-------|---------|
| Bot doesn't respond | Check webhook URL is reachable from Slack |
| 401 errors in logs | Verify signing secret matches |
| Missing permissions | Reinstall app with updated scopes |
| Rate limiting | HeliaCoreNexus auto-queues messages |
