# Example 04: Channel Bot (Slack)

A Slack bot that routes messages to HeliaCoreNexus agents.

## Run

```bash
# Set credentials (or run without for mock mode)
export HELIACORE_SLACK_BOT_TOKEN=xoxb-your-token
export HELIACORE_SLACK_SIGNING_SECRET=your-secret

# Start HeliaCoreNexus
heliacore demo

# Start the bot
python bot.py
```

## What you'll learn

- How channel adapters receive and parse messages
- How messages are routed to agents via the A2A Gateway
- How responses are formatted and sent back to Slack

## Note

In production, you don't need to write this code manually.
HeliaCoreNexus's built-in channel adapter handles everything at
`/v1/channels/slack/webhook`. This example shows the underlying flow.
