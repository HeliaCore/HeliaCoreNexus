# Google Workspace Integration Setup

Connect HeliaCoreNexus to Google Workspace (Google Chat) so your team can interact with AI agents in Google Chat spaces.

## Prerequisites

- Google Workspace account with admin access
- Google Cloud project with billing enabled
- HeliaCoreNexus running with a public HTTPS URL

## Step 1: Enable Google Chat API

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Select or create a project
3. Navigate to **APIs & Services** → **Enable APIs**
4. Search for and enable **Google Chat API**

## Step 2: Configure Chat App

1. Go to **APIs & Services** → **Google Chat API** → **Configuration**
2. Fill in:
   - **App name**: HeliaCoreNexus
   - **Avatar URL**: Your app icon URL
   - **Description**: AI digital workforce assistant
   - **Functionality**: Check both "Receive 1:1 messages" and "Join spaces and group conversations"
   - **Connection settings**: Select **App URL**
   - **App URL**: `https://agents.heliacore.com/v1/channels/google/webhook`

## Step 3: Create Service Account

1. Go to **IAM & Admin** → **Service Accounts**
2. **Create Service Account**:
   - Name: `heliacore-chat-bot`
   - Role: None needed (Chat API uses the app identity)
3. **Create Key** → **JSON** → Download the key file

## Step 4: Configure HeliaCoreNexus

```bash
# Via CLI
heliacore channel add google \
  --service-account-file /path/to/service-account.json \
  --project-id your-gcp-project-id

# Or via environment variables
export HELIACORE_CHANNELS_ENABLED=true
export HELIACORE_GOOGLE_SERVICE_ACCOUNT=/path/to/service-account.json
export HELIACORE_GOOGLE_PROJECT_ID=your-project-id
```

## Step 5: Deploy to Workspace

1. In Google Chat API Configuration, set **Visibility**:
   - For testing: **Specific people and groups**
   - For production: **Everyone in your organization**
2. Click **Save**

## Step 6: Test

In Google Chat:

1. Start a **Direct Message** with the HeliaCoreNexus app
2. Or **Add** it to a Space

```
@HeliaCoreNexus Analyze the latest sales report and identify trends
```

The bot responds with a [Card v2](https://developers.google.com/workspace/chat/api/reference/rest/v1/cards):

```
┌─────────────────────────────┐
│  HeliaCoreNexus             │
│  ─────────────              │
│  Data Analyst Agent         │
│                             │
│  Key findings:              │
│  • Revenue up 12% QoQ       │
│  • APAC fastest growing     │
│  • Product B declining      │
│                             │
│  [View Full Report]         │
│  [Schedule Follow-up]       │
└─────────────────────────────┘
```

## Authentication

Google Chat uses two verification methods:

1. **Bearer Token**: Google sends a bearer token in the Authorization header
2. **Project Verification**: HeliaCoreNexus verifies the token was issued for your project

## Card Formatting

Google Chat supports rich cards with:

| Component | Use Case |
|-----------|----------|
| Text Paragraph | Main response content |
| Decorated Text | Key-value pairs |
| Buttons | Actions (links, commands) |
| Dividers | Visual separation |
| Images | Charts, screenshots |
| Columns | Side-by-side layout |

## Troubleshooting

| Issue | Solution |
|-------|---------|
| App not visible | Check Visibility settings in Chat API config |
| 403 Forbidden | Verify service account has correct project |
| Messages not received | Ensure App URL is accessible from Google |
| Cards not rendering | Verify Card v2 JSON format |
