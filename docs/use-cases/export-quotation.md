# Use Case: Export Quotation Workflow

Automate the end-to-end export inquiry process — from receiving a customer email
to sending a multilingual quotation — using a team of 5 specialized AI agents.

## Scenario

A German customer emails requesting a quotation for M8 hex bolts (DIN 931 standard).

## Agent Team

| Agent | Role | Key Skills |
|-------|------|-----------|
| Inquiry Agent | Parse customer email, extract specs | NLP, entity extraction |
| Spec Agent | Match products in catalog | Knowledge search, spec matching |
| Quote Agent | Generate FOB quotation | Pricing, currency conversion |
| Reply Agent | Draft multilingual response | Translation, business writing |
| Follow-up Agent | Create CRM record, set reminders | CRM integration, scheduling |

## Workflow

```
Customer Email: "Mueller GmbH requests quote for M8×1.25 hex bolts DIN 931, 5000 pcs"
  │
  ▼
┌─────────────────────┐
│ 1. Inquiry Agent    │  Parse email → extract: M8×1.25, DIN 931, 5000 pcs, Germany
│    15 seconds       │
└──────────┬──────────┘
           │ 🧑 Human confirms scope: "Yes, proceed with quotation"
           ▼
┌─────────────────────┐
│ 2. Spec Agent       │  Search product catalog → match 3 products
│    20 seconds       │  Flag MOQ difference (min 1000 vs requested 5000) ✓
└──────────┬──────────┘
           ▼
┌─────────────────────┐
│ 3. Quote Agent      │  Generate FOB Kaohsiung quote
│    15 seconds       │  EUR/TWD conversion, payment terms: T/T 30 days
└──────────┬──────────┘
           │ 🧑 Manager reviews quote amount and delivery date
           ▼
┌─────────────────────┐
│ 4. Reply Agent      │  Draft email in English + German
│    20 seconds       │  Attach quotation PDF and spec sheet
└──────────┬──────────┘
           │ 🧑 Sales confirms email content → clicks send
           ▼
┌─────────────────────┐
│ 5. Follow-up Agent  │  Create CRM record for Mueller GmbH
│    10 seconds       │  Set 3-day follow-up reminder
└─────────────────────┘

Total: ~90 seconds of AI work + 3 human checkpoints
Previous manual process: ~4 hours
```

## API Flow

### 1. Submit the task

```bash
curl -X POST http://localhost:8080/v1/orchestrator/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Process Mueller GmbH export inquiry",
    "description": "German customer requesting quote for M8x1.25 DIN 931 hex bolts, 5000 pcs",
    "complexity": "standard",
    "tags": ["export", "quotation", "germany"]
  }'
```

### 2. Monitor progress via SSE

```javascript
const events = new EventSource('/v1/orchestrator/events');
events.addEventListener('task.progress', (e) => {
  const data = JSON.parse(e.data);
  console.log(`Phase: ${data.task.phase}, Agent: ${data.task.assignee_id}`);
});
```

### 3. Human approval at checkpoints

```bash
# Confirm task scope
curl -X POST http://localhost:8080/v1/orchestrator/tasks/{task_id}/confirm

# After review, approve result
curl -X POST http://localhost:8080/v1/orchestrator/tasks/{task_id}/approve
```

## Key Features Demonstrated

| Feature | How It's Used |
|---------|---------------|
| **Multi-Agent Pipeline** | 5 agents in sequence, each specializing |
| **Knowledge Search** | Product catalog and pricing database |
| **Human-in-the-Loop** | 3 approval checkpoints (scope, quote, send) |
| **Quality Gate** | Output reviewed before delivery |
| **Multilingual** | English + German business correspondence |
| **Audit Trail** | Complete record of every decision |

## Estimated Impact

| Metric | Manual Process | With HeliaCoreNexus |
|--------|---------------|---------------------|
| Quotation turnaround | 4 hours | 8 minutes (incl. human review) |
| Processing capacity | 3 quotes/day/person | 30+ quotes/day/person |
| Missed follow-ups | ~15% | ~0% (automated reminders) |
| Language errors | Occasional | Near-zero (AI + human review) |
