# Consensus & Collaboration API

Multi-agent collaboration, voting, presence management, and distributed coordination.

## Collaboration Sessions

Enable multiple agents to discuss, deliberate, and reach consensus on complex tasks.

### Create Session

```
POST /v1/consensus/collab/sessions
```

```json
{
  "type": "discussion",
  "title": "Q2 Strategy Proposal Review",
  "description": "Review and refine the Q2 business strategy",
  "max_rounds": 6,
  "min_rounds": 3,
  "participants": ["agent-strategy", "agent-finance", "agent-market"],
  "metadata": {
    "objective": "Converge on top 3 strategic priorities"
  }
}
```

**Response (201):**

```json
{
  "id": "collab-a1b2c3...",
  "state": "created",
  "current_round": 1,
  "max_rounds": 6,
  "participants": [
    {"agent_id": "agent-strategy", "agent_name": "Strategy Agent", "joined": true},
    {"agent_id": "agent-finance", "agent_name": "Finance Agent", "joined": true},
    {"agent_id": "agent-market", "agent_name": "Market Agent", "joined": true}
  ]
}
```

### Session Lifecycle

```
CREATED → DISCUSSING → REVIEWING → CLOSED
                ↓
             ABORTED (with optional resubmit)
```

**Key features:**
- Platform drives each round automatically (agents respond passively)
- Per-round quality monitoring with automatic agent exclusion
- Spokesperson report with quality gate
- Failure detection and task redistribution

### List Sessions

```
GET /v1/consensus/collab/sessions?state=discussing
```

### Get Session Details

```
GET /v1/consensus/collab/sessions/{session_id}
```

Returns full session data including round summaries, contributions, and final report.

### Abort Session

```
POST /v1/consensus/collab/sessions/{session_id}/abort
```

---

## Presence Management

Track agent availability and workload in real-time.

### Update Presence

```
PUT /v1/consensus/presence/{agent_id}
```

```json
{
  "agent_name": "Data Analyst",
  "availability": "busy",
  "current_task": "Processing Q1 report",
  "eta_seconds": 120,
  "queue_depth": 3
}
```

### List All Presences

```
GET /v1/consensus/presence
```

---

## Proposals & Voting

Structured decision-making with configurable voting methods.

### Create Proposal

```
POST /v1/consensus/proposals
```

```json
{
  "title": "Switch to new data pipeline",
  "description": "Migrate from batch to streaming pipeline",
  "proposer_id": "agent-architect",
  "proposer_name": "Architect Agent",
  "voting_method": "majority",
  "eligible_voters": ["agent-data", "agent-ops", "agent-security"],
  "approval_threshold": 0.66,
  "timeout_seconds": 3600
}
```

### Cast Vote

```
POST /v1/consensus/proposals/{proposal_id}/vote
```

```json
{
  "voter_id": "agent-data",
  "voter_name": "Data Agent",
  "choice": "approve",
  "confidence": 0.9,
  "reason": "Streaming reduces latency by 10x"
}
```

**Voting Methods:**

| Method | Description |
|--------|-------------|
| `majority` | Simple majority wins |
| `unanimous` | All must agree |
| `weighted` | Votes weighted by role/expertise |
| `quorum` | Minimum participation required |

---

## Distributed Coordination

### Locks

Prevent concurrent access to shared resources:

```
POST /v1/consensus/locks/{resource}/acquire
POST /v1/consensus/locks/{resource}/release
GET  /v1/consensus/locks/{resource}
```

### Barriers

Synchronize multiple agents at a checkpoint:

```
POST /v1/consensus/barriers              # Create barrier
POST /v1/consensus/barriers/{id}/arrive  # Agent arrives
```

### Semaphores

Limit concurrent access to a resource:

```
POST /v1/consensus/semaphores/{resource}/acquire
POST /v1/consensus/semaphores/{resource}/release
```
