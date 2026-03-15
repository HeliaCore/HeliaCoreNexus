# Channel Adapters API

Connect your AI agents to enterprise messaging platforms.

## Supported Platforms

| Platform | Webhook Path | Auth Method |
|----------|-------------|-------------|
| Microsoft Teams | `/v1/channels/teams/webhook` | Azure AD Bot Framework |
| Slack | `/v1/channels/slack/webhook` | HMAC-SHA256 signature |
| LINE | `/v1/channels/line/webhook` | Channel secret signature |
| Google Workspace | `/v1/channels/google/webhook` | Service account bearer token |

## Message Flow

```
User sends message in Teams/Slack/LINE/Google
  → Platform sends webhook to HeliaCoreNexus
  → Channel adapter verifies authenticity
  → Message normalized to unified format
  → Routed to appropriate agent via Gateway
  → Agent response formatted as rich message
  → Sent back to user in their platform
```

## Webhook Endpoint

```
POST /v1/channels/{provider}/webhook
```

Each platform sends its own webhook format. The channel adapter handles
verification and parsing automatically.

### Teams Webhook

Microsoft Teams sends Bot Framework activities. Configure your bot's
messaging endpoint to:

```
https://agents.heliacore.com/v1/channels/teams/webhook
```

Responses are formatted as [Adaptive Cards](https://adaptivecards.io/).

### Slack Webhook

Slack sends Events API payloads. Set your app's Request URL to:

```
https://agents.heliacore.com/v1/channels/slack/webhook
```

Responses use [Block Kit](https://api.slack.com/block-kit) formatting.

### LINE Webhook

LINE sends Messaging API webhooks. Set your channel's webhook URL to:

```
https://agents.heliacore.com/v1/channels/line/webhook
```

Responses use [Flex Messages](https://developers.line.biz/en/docs/messaging-api/using-flex-messages/).

### Google Workspace Webhook

Google Chat sends Pub/Sub or HTTP webhooks:

```
https://agents.heliacore.com/v1/channels/google/webhook
```

Responses use [Card v2](https://developers.google.com/chat/api/reference/rest/v1/cards) format.

## List Configured Channels

```
GET /v1/channels
```

```json
[
  {
    "provider": "slack",
    "enabled": true,
    "status": "connected",
    "last_message_at": "2026-03-15T10:30:00Z"
  },
  {
    "provider": "teams",
    "enabled": true,
    "status": "connected"
  }
]
```

## Channel Status

```
GET /v1/channels/{provider}/status
```

```json
{
  "provider": "slack",
  "status": "connected",
  "messages_received": 1250,
  "messages_sent": 1248,
  "errors": 2,
  "uptime_hours": 168
}
```

## Setup Guides

- [Microsoft Teams Setup](../channel-setup/teams.md)
- [Slack Setup](../channel-setup/slack.md)
- [LINE Setup](../channel-setup/line.md)
- [Google Workspace Setup](../channel-setup/google.md)
