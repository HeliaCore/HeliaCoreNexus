# Quick Start

Get HeliaCoreNexus running in under 5 minutes.

## Installation

```bash
pip install heliacore-nexus-core
```

## Start the Platform

```bash
# Demo mode — no external dependencies needed
heliacore demo
```

You'll see:

```
Starting HeliaCoreNexus Demo Mode
  No external dependencies required
  -> http://localhost:8080
  -> Dashboard: http://localhost:8080/app/
```

## Verify

```bash
curl http://localhost:8080/health
```

```json
{
  "status": "healthy",
  "version": "0.1.0",
  "mode": "demo"
}
```

## Register Your First Agent

```python
# my_agent.py
from a2a_adapter import BaseA2AAdapter, serve_agent

class MyAgent(BaseA2AAdapter):
    async def invoke(self, user_input: str, **kwargs) -> str:
        return f"Got it: {user_input}"

    def get_metadata(self):
        from a2a_adapter import AdapterMetadata
        return AdapterMetadata(
            name="My First Agent",
            description="A simple echo agent",
        )

serve_agent(MyAgent(), port=9000, nexus_url="http://localhost:8080")
```

```bash
python my_agent.py
```

## Send a Message

```bash
curl -X POST http://localhost:8080/v1/gateway/a2a/by-name/My%20First%20Agent \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":"1","method":"message/send","params":{"message":{"role":"user","messageId":"msg-1","parts":[{"kind":"text","text":"Hello!"}]}}}'
```

## Open the Dashboard

Visit [http://localhost:8080/app/](http://localhost:8080/app/) to see your agents in the AgentVerse 3D visualization.

## Next Steps

- [Installation Options](installation.md) — Docker, cloud, on-premise
- [API Reference](../api-reference/overview.md) — Full API documentation
- [Use Cases](../use-cases/) — Practical deployment scenarios
