# Microsoft Teams Integration Setup

Connect HeliaCoreNexus to Microsoft Teams so employees can interact with AI agents directly from Teams channels and chats.

## Prerequisites

- Microsoft 365 tenant with admin access
- Azure subscription (for Bot registration)
- HeliaCoreNexus running with a public URL
- HTTPS endpoint (required by Teams)

## Step 1: Register a Bot in Azure

1. Go to [Azure Portal](https://portal.azure.com) → **Azure Bot**
2. Click **Create** → Fill in:
   - **Bot handle**: `heliacore-nexus-bot`
   - **Pricing tier**: F0 (free) for testing
   - **Microsoft App ID**: Create new
3. After creation, go to **Configuration**:
   - **Messaging endpoint**: `https://agents.heliacore.com/v1/channels/teams/webhook`

## Step 2: Get App Credentials

From the Azure Bot resource:

1. Go to **Configuration** → Note the **Microsoft App ID**
2. Click **Manage Password** → **New client secret** → Note the **App Password**

## Step 3: Create Teams App Manifest

Create `manifest.json`:

```json
{
  "$schema": "https://developer.microsoft.com/en-us/json-schemas/teams/v1.16/MicrosoftTeams.schema.json",
  "manifestVersion": "1.16",
  "version": "1.0.0",
  "id": "YOUR-APP-ID",
  "developer": {
    "name": "Heliacore",
    "websiteUrl": "https://heliacore.com",
    "privacyUrl": "https://heliacore.com/privacy",
    "termsOfUseUrl": "https://heliacore.com/terms"
  },
  "name": {
    "short": "HeliaCoreNexus",
    "full": "HeliaCoreNexus AI Workforce"
  },
  "description": {
    "short": "AI digital workforce assistant",
    "full": "Interact with your AI agent team directly from Microsoft Teams"
  },
  "bots": [
    {
      "botId": "YOUR-APP-ID",
      "scopes": ["personal", "team", "groupChat"],
      "commandLists": [
        {
          "scopes": ["personal"],
          "commands": [
            {"title": "help", "description": "Show available commands"},
            {"title": "status", "description": "Check agent status"},
            {"title": "task", "description": "Submit a new task"}
          ]
        }
      ]
    }
  ],
  "permissions": ["identity", "messageTeamMembers"],
  "validDomains": ["agents.heliacore.com"]
}
```

## Step 4: Install the App

1. Go to **Teams Admin Center** → **Manage apps** → **Upload new app**
2. Upload a ZIP containing `manifest.json` + icons
3. Or sideload via Teams → **Apps** → **Manage your apps** → **Upload a custom app**

## Step 5: Configure HeliaCoreNexus

```bash
# Via CLI
heliacore channel add teams \
  --app-id YOUR-MICROSOFT-APP-ID \
  --app-password YOUR-APP-PASSWORD

# Or via environment variables
export HELIACORE_CHANNELS_ENABLED=true
export HELIACORE_TEAMS_APP_ID=your-app-id
export HELIACORE_TEAMS_APP_PASSWORD=your-app-password
```

## Step 6: Test

In Teams, send a message to the bot:

```
@HeliaCoreNexus I need help resetting my VPN password
```

The bot responds with an [Adaptive Card](https://adaptivecards.io/) containing:
- Agent response text
- Action buttons (Approve, Escalate, View Details)
- Task tracking information

## Response Formats

Teams responses use Adaptive Cards for rich formatting:

```
┌────────────────────────────────┐
│  HeliaCoreNexus                │
│                                │
│  IT Helpdesk Agent             │
│  ─────────────────────         │
│  Your account was locked after │
│  5 failed login attempts. I've │
│  unlocked it — please try      │
│  connecting again.             │
│                                │
│  [✓ Resolved] [↗ Escalate]    │
│                                │
│  Task: #IT-2026-0315-001       │
└────────────────────────────────┘
```

## Troubleshooting

| Issue | Solution |
|-------|---------|
| Bot doesn't respond | Verify messaging endpoint URL in Azure |
| 401 Unauthorized | Check App ID and App Password match |
| Messages not delivered | Ensure bot is installed in the Teams channel |
| Adaptive Cards not rendering | Verify Teams client version supports cards |
| Timeout errors | Check HeliaCoreNexus is accessible from Azure |

## Security Notes

- All communication is encrypted (HTTPS required by Teams)
- Azure AD validates bot identity on every request
- HeliaCoreNexus verifies the JWT token from Azure Bot Service
- Conversation data is not stored by default (configurable)
