# LINE Integration Setup

Connect HeliaCoreNexus to LINE so customers can interact with your AI agents via LINE messaging.

## Prerequisites

- LINE Developers account ([developers.line.biz](https://developers.line.biz))
- A LINE Messaging API channel
- HeliaCoreNexus running with a public HTTPS URL

## Step 1: Create a LINE Channel

1. Go to [LINE Developers Console](https://developers.line.biz/console/)
2. Create a **Provider** (or select existing)
3. Create a **Messaging API channel**:
   - Channel name: `HeliaCoreNexus`
   - Channel description: Your AI workforce assistant
   - Category: Business
4. Note the **Channel ID** and **Channel secret**

## Step 2: Issue a Channel Access Token

1. In the channel settings, go to **Messaging API** tab
2. Click **Issue** under **Channel access token (long-lived)**
3. Note the generated token

## Step 3: Set Webhook URL

In the **Messaging API** tab:

1. **Webhook URL**: `https://agents.heliacore.com/v1/channels/line/webhook`
2. Toggle **Use webhook** → ON
3. Optionally disable **Auto-reply messages** (HeliaCoreNexus handles all responses)

## Step 4: Configure HeliaCoreNexus

```bash
# Via CLI
heliacore channel add line \
  --channel-secret YOUR-CHANNEL-SECRET \
  --access-token YOUR-CHANNEL-ACCESS-TOKEN

# Or via environment variables
export HELIACORE_CHANNELS_ENABLED=true
export HELIACORE_LINE_CHANNEL_SECRET=your-channel-secret
export HELIACORE_LINE_ACCESS_TOKEN=your-access-token
```

## Step 5: Add the Bot as a Friend

1. In LINE Developers Console, find the **QR code** for your bot
2. Scan with the LINE app to add as a friend
3. Send a test message

## Step 6: Test

Send a message to the bot in LINE:

```
Where is my order #12345?
```

The bot responds with a [Flex Message](https://developers.line.biz/en/docs/messaging-api/using-flex-messages/):

```
┌─────────────────────────┐
│  Customer Service Agent  │
│  ───────────────────     │
│                          │
│  Order #12345 shipped    │
│  on March 12, 2026.     │
│                          │
│  Tracking: ABC-123      │
│  Status: In Transit      │
│  ETA: March 17           │
│                          │
│  [Track Package]         │
│  [Contact Support]       │
└─────────────────────────┘
```

## Rich Message Types

LINE supports various message formats:

| Type | Use Case |
|------|----------|
| Text | Simple responses |
| Flex Message | Rich cards with buttons and layouts |
| Image | Visual content (charts, diagrams) |
| Quick Reply | Suggested follow-up actions |
| Carousel | Multiple options/results |

## Webhook Verification

LINE uses **X-Line-Signature** header for webhook verification:

- Every webhook request includes a signature header
- HeliaCoreNexus validates using HMAC-SHA256 with your channel secret
- Invalid signatures are rejected with 401

## Troubleshooting

| Issue | Solution |
|-------|---------|
| Webhook verification fails | Verify channel secret is correct |
| Bot doesn't respond | Check webhook URL and "Use webhook" is ON |
| Flex Messages not showing | Verify LINE app version supports Flex Messages |
| Rate limited | LINE has limits per minute; HeliaCoreNexus auto-queues |

## LINE-Specific Features

- **Rich Menu**: Configure a bottom menu with common actions
- **Quick Reply**: Suggest follow-up questions after each response
- **Group Chats**: Bot can participate in group conversations (requires separate permission)
- **LINE LIFF**: Deep-link to the AgentVerse dashboard from LINE
