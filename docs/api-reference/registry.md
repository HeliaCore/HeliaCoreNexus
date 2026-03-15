# Agent Registry API

Manage AI agent registration, discovery, and health monitoring.

## Register Agent

```
POST /v1/registry/agents
```

Register a new agent with the platform.

**Request Body:**

```json
{
  "name": "Customer Service Agent",
  "description": "Handles customer inquiries via knowledge base lookup",
  "url": "http://your-agent-host:9000",
  "version": "1.0.0",
  "skills": [
    {
      "id": "faq-lookup",
      "name": "FAQ Lookup",
      "description": "Search knowledge base for answers",
      "tags": ["knowledge", "search"],
      "input_modes": ["text"],
      "output_modes": ["text"]
    }
  ],
  "input_modes": ["text"],
  "output_modes": ["text"],
  "streaming": false,
  "tags": ["customer-service", "tier-1"],
  "tenant_id": "acme-corp"
}
```

**Response (201):**

```json
{
  "id": "a3f8c2d1-...",
  "name": "Customer Service Agent",
  "url": "http://your-agent-host:9000",
  "version": "1.0.0",
  "skills": [...],
  "health": {
    "status": "unknown",
    "last_check": null,
    "latency_ms": null
  },
  "registered_at": "2026-03-15T10:00:00Z"
}
```

## List Agents

```
GET /v1/registry/agents
```

**Query Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `name` | string | Filter by agent name |
| `skill` | string | Filter by skill ID |
| `tag` | string | Filter by tag |
| `tenant_id` | string | Filter by tenant |
| `framework` | string | Filter by framework |
| `limit` | int | Max results (1-500, default: 50) |
| `offset` | int | Pagination offset |

**Example:**

```bash
curl "http://localhost:8080/v1/registry/agents?tag=customer-service&limit=10"
```

## Get Agent Details

```
GET /v1/registry/agents/{agent_id}
```

Returns full agent information including current health status.

## Deregister Agent

```
DELETE /v1/registry/agents/{agent_id}
```

Returns `204 No Content` on success.

## Registry Statistics

```
GET /v1/registry/stats
```

**Response:**

```json
{
  "total_agents": 5,
  "healthy": 4,
  "degraded": 0,
  "down": 1,
  "unknown": 0
}
```

## Health Status

The platform automatically monitors registered agents. Health statuses:

| Status | Description |
|--------|-------------|
| `up` | Agent is responding normally |
| `degraded` | Agent is responding but with high latency |
| `down` | Agent is unreachable |
| `unknown` | Not yet checked |
