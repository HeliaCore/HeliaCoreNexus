# API Reference

HeliaCoreNexus exposes a comprehensive REST API for managing AI agent workflows.
All endpoints are available under the base URL (default: `http://localhost:8080`).

## Authentication

All API calls (except `/health` and `/docs`) require authentication:

```bash
curl -H "Authorization: Bearer YOUR_API_KEY" \
     http://localhost:8080/v1/agents
```

In demo mode, authentication is optional.

## Interactive Docs

Start the platform and visit:
- **Swagger UI**: [http://localhost:8080/docs](http://localhost:8080/docs)
- **ReDoc**: [http://localhost:8080/redoc](http://localhost:8080/redoc)

## API Sections

| Section | Base Path | Description |
|---------|-----------|-------------|
| [Registry](registry.md) | `/v1/registry` | Agent registration, discovery, and health |
| [Gateway](gateway.md) | `/v1/gateway` | A2A message routing to agents |
| [Orchestrator](orchestrator.md) | `/v1/orchestrator` | Task submission, lifecycle, and streaming |
| [Consensus](consensus.md) | `/v1/consensus` | Collaboration sessions, voting, presence |
| [Channels](channels.md) | `/v1/channels` | Enterprise messaging integration |
| [LLM Gateway](llm.md) | `/v1/llm` | Multi-model LLM routing |
| [Enterprise RAG](rag.md) | `/v1/rag` | Hybrid search, knowledge graph, temporal RAG |
| [Knowledge](knowledge.md) | `/v1/knowledge` | Semantic search and knowledge graph |
| [Files](files.md) | `/v1/files` | File upload and management |
| [Demo](demo.md) | `/v1/demo` | Demo sandbox management |

## Common Patterns

### Pagination

List endpoints support `limit` and `offset`:

```bash
GET /v1/registry/agents?limit=20&offset=0
```

### Filtering

Most list endpoints support query parameter filters:

```bash
GET /v1/registry/agents?tag=customer-service&tenant_id=acme
GET /v1/orchestrator/tasks?phase=running&assignee_id=agent-123
```

### Real-Time Events (SSE)

Subscribe to task lifecycle events:

```bash
curl -N http://localhost:8080/v1/orchestrator/events \
  -H "Accept: text/event-stream"
```

Events include: `task.created`, `task.dispatched`, `task.completed`, `task.failed`

### Error Responses

All errors follow a consistent format:

```json
{
  "detail": "Agent not found",
  "status_code": 404
}
```

| Status | Meaning |
|--------|---------|
| 400 | Invalid request |
| 401 | Missing or invalid authentication |
| 404 | Resource not found |
| 409 | Conflict (duplicate, already claimed) |
| 429 | Rate limit exceeded |
| 502 | Upstream agent error |
| 503 | Service unavailable |
