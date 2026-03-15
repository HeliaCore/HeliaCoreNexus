# A2A Gateway API

Route messages to registered agents using the [A2A Protocol](https://github.com/google/A2A) (JSON-RPC 2.0).

## Send Message to Agent

### By Agent ID

```
POST /v1/gateway/a2a/{agent_id}
Content-Type: application/json
```

### By Agent Name

```
POST /v1/gateway/a2a/by-name/{agent_name}
Content-Type: application/json
```

### By Skill

```
POST /v1/gateway/a2a/by-skill/{skill_id}
Content-Type: application/json
```

Routes to the best available agent with the specified skill.

**Request Body (A2A JSON-RPC):**

```json
{
  "jsonrpc": "2.0",
  "id": "req-001",
  "method": "message/send",
  "params": {
    "message": {
      "role": "user",
      "messageId": "msg-001",
      "parts": [
        {
          "kind": "text",
          "text": "What is the status of order #12345?"
        }
      ]
    }
  }
}
```

**Response:**

```json
{
  "jsonrpc": "2.0",
  "id": "req-001",
  "result": {
    "artifacts": [
      {
        "parts": [
          {
            "kind": "text",
            "text": "Order #12345 shipped on March 12. Tracking: ABC123."
          }
        ]
      }
    ],
    "status": {
      "state": "completed"
    }
  }
}
```

**Response Headers:**

| Header | Description |
|--------|-------------|
| `X-Nexus-Response-Size` | Response size in bytes |
| `X-Nexus-Chunked` | `true` if response was auto-chunked |
| `X-Nexus-Chunk-Id` | Chunk ID for retrieval (if chunked) |

**Error Codes:**

| Status | Description |
|--------|-------------|
| 404 | Agent not found or unhealthy |
| 429 | Rate limit exceeded |
| 502 | Agent returned an error |
| 504 | Agent timeout |

## Streaming Responses

Add the `Accept: text/event-stream` header to receive streaming responses:

```bash
curl -N -X POST http://localhost:8080/v1/gateway/a2a/by-name/MyAgent \
  -H "Content-Type: application/json" \
  -H "Accept: text/event-stream" \
  -d '...'
```

## Large Response Chunking

Responses exceeding the chunk threshold are automatically split.
Retrieve chunks individually:

```
GET /v1/gateway/chunks/{chunk_id}         # Chunk metadata
GET /v1/gateway/chunks/{chunk_id}/{index} # Individual chunk data
```

## Routing Logic

The gateway selects agents based on:

1. **Health status** — Only routes to `up` agents
2. **Skill matching** — Matches requested skill to agent capabilities
3. **Load balancing** — Distributes across available agents
4. **Tenant isolation** — Routes within the correct tenant
