# Task Orchestrator API

Submit tasks, track their lifecycle, and receive real-time updates.

## Task Lifecycle

Every task progresses through well-defined phases:

```
INTAKE → QUEUED → DISPATCHING → RUNNING → REVIEWING → COMPLETED
                                                ↓
                                             FAILED
```

Key features:
- **Automatic agent selection** based on skills, availability, and workload
- **Human-in-the-Loop** confirmation before execution (optional)
- **Quality review** before task completion
- **Deadline management** with automatic requeue on timeout

## Submit Task

```
POST /v1/orchestrator/tasks
```

**Request Body:**

```json
{
  "title": "Analyze Q1 sales report",
  "description": "Review the Q1 2026 sales data and identify key trends",
  "preferred_agents": ["data-analyst"],
  "complexity": "standard",
  "tags": ["analysis", "quarterly"],
  "tenant_id": "acme-corp"
}
```

**Response (201):**

```json
{
  "task_id": "otask-a1b2c3d4e5f6",
  "title": "Analyze Q1 sales report",
  "phase": "intake",
  "assignee_id": null,
  "participants": [],
  "created_at": "2026-03-15T10:00:00Z"
}
```

### Complexity Levels

| Level | Description | Typical Duration |
|-------|-------------|-----------------|
| `simple` | Single agent, straightforward | < 2 min |
| `standard` | Single agent, moderate reasoning | 2-10 min |
| `complex` | May involve multiple agents | 10-30 min |
| `epic` | Multi-agent collaboration required | 30+ min |

## List Tasks

```
GET /v1/orchestrator/tasks
```

**Query Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `phase` | string | Filter by phase (comma-separated) |
| `assignee_id` | string | Filter by assigned agent |
| `participant_id` | string | Filter by participant |
| `limit` | int | Max results (1-200, default: 50) |

**Example:**

```bash
curl "http://localhost:8080/v1/orchestrator/tasks?phase=running,reviewing"
```

## Get Task Details

```
GET /v1/orchestrator/tasks/{task_id}
```

Returns full task information including phase history, scope, and result.

## Confirm Task Scope

```
POST /v1/orchestrator/tasks/{task_id}/confirm
```

When a task enters the `waiting_confirmation` phase, a human must confirm
the scope before execution begins. This is a key Human-in-the-Loop checkpoint.

## Cancel Task

```
POST /v1/orchestrator/tasks/{task_id}/cancel
```

Cancel a task at any phase. Returns `204 No Content`.

## Get Task Result

```
GET /v1/orchestrator/tasks/{task_id}/result
```

Retrieve the final output of a completed task.

## Real-Time Event Stream

```
GET /v1/orchestrator/events
Accept: text/event-stream
```

Subscribe to Server-Sent Events for task lifecycle updates.

**Event Types:**

| Event | Description |
|-------|-------------|
| `task.created` | New task submitted |
| `task.confirmed` | Scope confirmed by human |
| `task.dispatched` | Sent to agent |
| `task.accepted` | Agent accepted the task |
| `task.progress` | Execution progress update |
| `task.result` | Agent submitted result |
| `task.completed` | Task fully completed |
| `task.failed` | Task failed |
| `task.cancelled` | Task cancelled |

**Example (JavaScript):**

```javascript
const events = new EventSource('http://localhost:8080/v1/orchestrator/events');
events.onmessage = (e) => {
  const data = JSON.parse(e.data);
  console.log(`Task ${data.task_id}: ${data.event}`);
};
```
