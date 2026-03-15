# Use Case: AI-Powered Customer Service

Deploy AI agents as first-line customer service representatives, handling inquiries
via LINE, Teams, Slack, or Google Workspace with knowledge-base-backed answers.

## Scenario

A customer messages via LINE:

> "Where is my order #12345? I placed it last week."

## Workflow

```
Customer (LINE)
  │
  ▼
LINE Webhook → Channel Adapter
  │  Verifies X-Line-Signature
  │  Parses to unified ChannelMessage
  ▼
Task Orchestrator
  │  Complexity: SIMPLE
  │  Auto-assigns to Customer Service Agent
  ▼
Customer Service Agent
  │  1. Searches order database via Knowledge API
  │  2. Retrieves shipping status
  │  3. Composes friendly response
  ▼
Response → LINE Flex Message
  │
  ▼
Customer sees rich card with:
  - Order status and tracking
  - Estimated delivery date
  - Action buttons (Track / Contact Human)
```

## API Flow

### 1. Customer message arrives via webhook

```
POST /v1/channels/line/webhook
```

The channel adapter automatically:
- Verifies the LINE signature
- Parses the message
- Creates a task in the orchestrator

### 2. Agent queries the knowledge base

```bash
POST /v1/knowledge/search
{
  "query": "order #12345 shipping status",
  "namespace": "orders",
  "top_k": 3
}
```

### 3. Response sent back via LINE

The agent's response is automatically formatted as a LINE Flex Message
with tracking information, status badges, and action buttons.

## Multi-Channel Support

The same agent serves all channels with platform-native formatting:

| Channel | Response Format | Rich Features |
|---------|----------------|--------------|
| LINE | Flex Message | Carousel, Quick Reply, Rich Menu |
| Teams | Adaptive Card | Action buttons, Input forms |
| Slack | Block Kit | Buttons, Menus, Modal dialogs |
| Google | Card v2 | Decorated text, Buttons, Images |

## Escalation Rules

```
Customer query
  │
  ├── Simple (FAQ, order status) → Auto-resolve, no human needed
  │
  ├── Standard (complaint, refund) → Agent drafts response
  │                                   → Human reviews before sending
  │
  └── Complex (legal, high-value) → Immediately escalate to human
                                     → Agent provides context summary
```

Configure escalation thresholds:

```json
{
  "auto_resolve": {
    "max_complexity": "simple",
    "confidence_threshold": 0.85
  },
  "human_review": {
    "complexity": ["standard"],
    "keywords": ["refund", "complaint", "cancel"]
  },
  "immediate_escalation": {
    "complexity": ["complex"],
    "keywords": ["lawyer", "lawsuit", "regulatory"]
  }
}
```

## Key Features Demonstrated

| Feature | How It's Used |
|---------|---------------|
| **Multi-Channel** | Same agent, 4 platforms, native formatting |
| **Knowledge Search** | Order database, FAQ, product info |
| **Auto-Resolution** | Simple queries handled without human |
| **Smart Escalation** | Complex cases escalated with context |
| **Conversation Memory** | Agent remembers context within session |
| **Audit Trail** | Every interaction logged for compliance |

## Estimated Impact

| Metric | Before | After |
|--------|--------|-------|
| First response time | 2 hours | 15 seconds |
| Auto-resolution rate | 0% | 65% |
| Agent capacity | 50 tickets/day/person | 300+ tickets/day/person |
| Customer satisfaction | 3.5/5 | 4.4/5 |
| After-hours coverage | None | 24/7 |
