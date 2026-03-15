# LLM Gateway API

Multi-model LLM routing with automatic failover, pool separation, and health monitoring.

## Chat Completion

```
POST /v1/llm/chat
```

OpenAI-compatible chat completion endpoint with automatic backend selection and failover.

**Request:**

```json
{
  "model": "default",
  "messages": [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Summarize this document..."}
  ],
  "temperature": 0.7,
  "max_tokens": 2000,
  "stream": false
}
```

**Response:**

```json
{
  "id": "chatcmpl-...",
  "object": "chat.completion",
  "model": "qwen3.5-122b",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "Here is the summary..."
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 150,
    "completion_tokens": 200,
    "total_tokens": 350
  }
}
```

**Response Headers:**

| Header | Description |
|--------|-------------|
| `X-LLM-Backend` | Which backend served the request |
| `X-LLM-Route-Reason` | Why this backend was selected |

### Streaming

Set `"stream": true` for Server-Sent Events streaming:

```bash
curl -N -X POST http://localhost:8080/v1/llm/chat \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Hello"}],"stream":true}'
```

### Pool Separation

Route requests to specific backend pools:

```bash
# Platform-internal requests (orchestration, coordination)
curl -X POST /v1/llm/chat \
  -H "X-LLM-Purpose: platform" ...

# Agent-facing requests
curl -X POST /v1/llm/chat \
  -H "X-LLM-Purpose: agent" ...
```

## Embeddings

```
POST /v1/llm/embeddings
```

OpenAI-compatible embeddings endpoint:

```json
{
  "input": ["Hello world", "How are you?"],
  "model": "default"
}
```

## Backend Health

```
GET /v1/llm/health
```

```json
{
  "backends": [
    {
      "name": "primary",
      "model_name": "qwen3.5-122b",
      "status": "healthy",
      "latency_ms": 45.2,
      "total_slots": 4,
      "idle_slots": 2
    }
  ]
}
```

## Statistics

```
GET /v1/llm/stats
```

```json
{
  "total_requests": 1250,
  "primary_requests": 1100,
  "fallback_requests": 150,
  "errors": 12
}
```

## Features

- **Auto-failover**: If the primary model is unavailable, requests automatically route to backup models
- **Health-aware routing**: Selects backends based on latency, availability, and slot utilization
- **Pool separation**: Platform and agent requests can use dedicated backend pools
- **Cost tracking**: Per-request token usage and cost recording
