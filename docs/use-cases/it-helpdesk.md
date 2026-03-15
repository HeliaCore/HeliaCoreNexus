# Use Case: IT Service Desk Automation

Automate routine IT support requests (VPN issues, account recovery, password resets)
while maintaining human escalation for complex cases.

## Scenario

An employee messages via Microsoft Teams:

> "I can't connect to the VPN. It keeps saying authentication failed."

## Workflow

```
Employee (Teams)
  │
  ▼
Channel Adapter receives webhook
  │
  ▼
Task Orchestrator creates task
  │  - complexity: simple
  │  - auto-assigns to IT Helpdesk Agent
  ▼
IT Helpdesk Agent
  │  1. Checks account status (locked? expired?)
  │  2. Verifies VPN configuration version
  │  3. Reviews recent password changes
  │  4. Determines resolution
  ▼
  ┌─────────────────────┐
  │ Auto-resolvable?    │
  ├─── YES ────────────►│ Agent sends fix via Teams
  │                     │ "Your account was locked after
  │                     │  5 failed attempts. Unlocked."
  │                     │
  └─── NO ─────────────►│ Escalate to human IT staff
                        │ Task enters REVIEWING phase
                        │ Human takes over in dashboard
                        └─────────────────────┘
```

## API Flow

### 1. Incoming message via Teams webhook

```
POST /v1/channels/teams/webhook
```

The channel adapter parses the Teams payload and creates a task:

### 2. Task auto-created

```json
{
  "title": "VPN authentication failure — employee John Smith",
  "description": "Employee reports VPN connection failing with auth error",
  "complexity": "simple",
  "tags": ["vpn", "authentication", "tier-1"]
}
```

### 3. Agent processes and responds

The platform routes the task to the IT Helpdesk Agent, which:

- Queries the knowledge base for VPN troubleshooting runbooks
- Checks user account status via API integration
- Returns resolution or escalation recommendation

### 4. Response sent back via Teams

```json
{
  "text": "Hi John, I found the issue. Your account was locked after 5 failed login attempts at 2:15 PM. I've unlocked it — please try connecting again with your current password. If it still doesn't work, I'll connect you with our IT team.",
  "rich_content": { ... }  // Teams Adaptive Card with action buttons
}
```

## Key Features Demonstrated

| Feature | How It's Used |
|---------|---------------|
| **Channel Integration** | Teams webhook → unified message format |
| **Auto Task Routing** | Skill-based agent selection |
| **Knowledge Search** | IT runbook lookup for troubleshooting steps |
| **Human Escalation** | Complex cases escalated to human IT staff |
| **Audit Trail** | Every action logged for compliance |

## Setup

```bash
# 1. Start HeliaCoreNexus
heliacore serve --mode full

# 2. Register IT Helpdesk Agent
curl -X POST http://localhost:8080/v1/registry/agents \
  -d '{
    "name": "IT Helpdesk Agent",
    "url": "http://your-agent-host:9000",
    "skills": [{"id": "it-support", "name": "IT Support", "tags": ["vpn","account","password"]}]
  }'

# 3. Configure Teams channel
heliacore channel add teams \
  --app-id YOUR_APP_ID \
  --app-password YOUR_APP_PASSWORD
```

## Metrics

Typical results after deployment:

| Metric | Before | After |
|--------|--------|-------|
| Average resolution time | 45 min | 3 min (auto-resolved) |
| Tickets handled per hour | 8 | 50+ |
| Human escalation rate | 100% | ~20% |
| Employee satisfaction | 3.2/5 | 4.6/5 |
