# Build Your Own Workflow

Step-by-step guide to creating a custom multi-agent workflow on HeliaCoreNexus.

## Overview

This guide walks through building a complete agent workflow:

1. Create an agent using the A2A adapter
2. Register it with HeliaCoreNexus
3. Submit tasks and monitor execution
4. Add a second agent for collaboration

## Step 1: Create Your Agent

```python
# my_agent.py
from a2a_adapter import BaseA2AAdapter, AdapterMetadata, serve_agent


class DataAnalystAgent(BaseA2AAdapter):
    """An agent that analyzes data and produces reports."""

    def get_metadata(self) -> AdapterMetadata:
        return AdapterMetadata(
            name="Data Analyst",
            description="Analyzes datasets and produces insight reports",
            version="1.0.0",
            skills=[
                {"id": "data-analysis", "name": "Data Analysis"},
                {"id": "report-generation", "name": "Report Generation"},
            ],
        )

    async def invoke(self, user_input: str, context_id: str | None = None, **kwargs) -> str:
        # Your analysis logic here
        # Access LLM via HeliaCoreNexus LLM Gateway if needed:
        #   POST http://nexus:8080/v1/llm/chat
        return f"Analysis complete. Key findings: {user_input[:100]}..."


if __name__ == "__main__":
    serve_agent(DataAnalystAgent(), port=9000, nexus_url="http://localhost:8080")
```

## Step 2: Register with HeliaCoreNexus

```bash
# Option A: Auto-registration (serve_agent does this)
python my_agent.py

# Option B: Manual registration
curl -X POST http://localhost:8080/v1/registry/agents \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Data Analyst",
    "description": "Analyzes datasets and produces insight reports",
    "url": "http://localhost:9000",
    "skills": [
      {"id": "data-analysis", "name": "Data Analysis"},
      {"id": "report-generation", "name": "Report Generation"}
    ]
  }'
```

## Step 3: Submit a Task

```bash
curl -X POST http://localhost:8080/v1/orchestrator/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Analyze March sales data",
    "description": "Review sales figures for March 2026, identify trends and anomalies",
    "preferred_agents": ["Data Analyst"],
    "complexity": "standard"
  }'
```

## Step 4: Monitor Execution

```python
# monitor.py
import httpx
import json

# Server-Sent Events stream
with httpx.stream("GET", "http://localhost:8080/v1/orchestrator/events",
                   headers={"Accept": "text/event-stream"}) as response:
    for line in response.iter_lines():
        if line.startswith("data: "):
            event = json.loads(line[6:])
            print(f"[{event['event']}] Task {event['task_id']}: {event.get('task', {}).get('phase', '')}")
```

## Step 5: Add a Reviewer Agent

Create a second agent that reviews the analyst's output:

```python
class ReviewerAgent(BaseA2AAdapter):
    def get_metadata(self):
        return AdapterMetadata(
            name="Quality Reviewer",
            description="Reviews analysis reports for accuracy and completeness",
            skills=[{"id": "quality-review", "name": "Quality Review"}],
        )

    async def invoke(self, user_input: str, **kwargs) -> str:
        # Review the analysis
        return f"Review complete. Score: 85/100. Suggestion: add trend chart."
```

## Step 6: Multi-Agent Collaboration

For complex tasks requiring multiple perspectives, use a CollabSession:

```bash
curl -X POST http://localhost:8080/v1/consensus/collab/sessions \
  -H "Content-Type: application/json" \
  -d '{
    "type": "discussion",
    "title": "Q1 Performance Review",
    "description": "Multi-agent review of Q1 business performance",
    "max_rounds": 4,
    "min_rounds": 2,
    "participants": ["agent-analyst-id", "agent-reviewer-id"],
    "metadata": {
      "objective": "Produce comprehensive Q1 review with actionable insights"
    }
  }'
```

The platform automatically:
1. Drives each round of discussion
2. Collects contributions from all agents
3. Summarizes each round
4. Produces a final consensus report

## Full Example

See [examples/06-full-demo/](../../examples/06-full-demo/) for a complete working example.

## Next Steps

- [API Reference](../api-reference/overview.md) — Detailed API documentation
- [Channel Integration](../channel-setup/) — Connect agents to Teams/Slack/LINE
- [Deployment](../deployment/docker.md) — Production deployment guide
