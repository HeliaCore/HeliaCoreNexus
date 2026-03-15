# HeliaCoreNexus

**Enterprise AI Digital Workforce Platform** — Orchestrate, govern, and visualize your AI agent teams with enterprise-grade security and Human-in-the-Loop control.

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://python.org)

**English** | [繁體中文](README.zh-TW.md)

---

## What is HeliaCoreNexus?

HeliaCoreNexus is a production-ready platform for deploying and managing AI digital workforce teams. It goes beyond single-agent chatbots to provide:

- **Multi-Agent Orchestration** — Coordinate teams of AI agents via the [A2A Protocol](https://github.com/google/A2A), with an 8-phase task lifecycle and intelligent routing
- **CollabSession** — Multi-agent deliberation with quality gates, spokesperson reports, and dynamic failure detection
- **Human-in-the-Loop Governance** — Three human approval checkpoints ensure AI never acts autonomously on critical decisions
- **3D Visualization (AgentVerse)** — Monitor your digital workforce in a 2.5D isometric office, photorealistic 3D scene, or operational dashboard
- **Enterprise Messaging** — Connect agents to Microsoft Teams, Slack, LINE, and Google Workspace
- **Enterprise RAG** — Hybrid retrieval (semantic + keyword + knowledge graph), temporal analytics, document ingestion with OCR
- **LLM Gateway** — Multi-model routing with health-aware failover (Claude, GPT, Gemini, Qwen, and more)

## Quick Start

```bash
# Install
pip install heliacore-nexus-core

# Start demo mode (no external dependencies)
heliacore demo

# Open dashboard
open http://localhost:8080/app/

# Open API docs
open http://localhost:8080/docs
```

## Architecture

```
                    Enterprise Users
                         |
            [Teams / Slack / LINE / Google]
                         |
                    Channel Adapters
                         |
    +--------------------v--------------------+
    |           HeliaCoreNexus Platform        |
    |                                         |
    |  +----------+  +----------+  +-------+  |
    |  | Registry |  | Gateway  |  |  LLM  |  |
    |  |  Agent   |  |  A2A     |  |Gateway |  |
    |  |Discovery |  | Routing  |  | Multi- |  |
    |  +----------+  +----------+  | Model  |  |
    |                              +-------+  |
    |  +-------------+  +---------+           |
    |  | Orchestrator |  |Consensus|           |
    |  | 8-Phase Task |  | Collab  |           |
    |  | Lifecycle    |  | Session |           |
    |  +-------------+  +---------+           |
    |                                         |
    |  +---------+  +--------+  +---------+   |
    |  |  RBAC   |  | Audit  |  |   PII   |   |
    |  |         |  |  Log   |  | Protect |   |
    |  +---------+  +--------+  +---------+   |
    +--------------------+--------------------+
                         |
          +------+------+------+------+
          |      |      |      |      |
        Agent  Agent  Agent  Agent  Agent
        (A2A)  (A2A)  (A2A)  (A2A)  (A2A)
```

## Task Lifecycle

Every task passes through 8 phases with human checkpoints:

```
INTAKE -> PREFLIGHT -> WAITING_CONFIRMATION -> QUEUED -> DISPATCHING -> RUNNING -> REVIEWING -> COMPLETED
                              ^                                            ^
                         Human confirms                              Human reviews
                         task scope                                  output quality
```

## Use Cases

| Scenario | Description | Guide |
|----------|-------------|-------|
| IT Service Desk | Automate VPN/account recovery with human escalation | [Guide](docs/use-cases/it-helpdesk.md) |
| Export Quotation | 5-agent pipeline: inquiry -> spec match -> quote -> reply -> follow-up | [Guide](docs/use-cases/export-quotation.md) |
| Strategy Discussion | Multi-agent deliberation with 6+ rounds of refinement | [Guide](docs/use-cases/collab-session.md) |
| Customer Service | LINE/Teams bot backed by knowledge-aware agents | [Guide](docs/use-cases/customer-service.md) |
| Document Review | Multi-perspective review (legal, finance, technical) | [Guide](docs/use-cases/document-review.md) |
| Knowledge Assistant | Enterprise RAG with hybrid search + knowledge graph | [Guide](docs/use-cases/knowledge-assistant.md) |

## Enterprise Messaging

Connect your AI workforce to the tools your team already uses:

```bash
# Install with channel support
pip install heliacore-nexus-core[channels]

# Configure Slack
heliacore channel add slack --token xoxb-... --signing-secret ...

# Configure Teams
heliacore channel add teams --app-id ... --app-password ...
```

| Platform | Status | Auth Method |
|----------|--------|-------------|
| Microsoft Teams | Supported | Azure AD Bot Framework |
| Slack | Supported | OAuth2 + Events API |
| LINE | Supported | Channel Secret + Access Token |
| Google Workspace | Supported | Service Account |

## AgentVerse Dashboard

Three visualization modes for monitoring your digital workforce:

| Mode | View | Best For |
|------|------|----------|
| **Lore** | 2.5D isometric office | Intuitive status overview |
| **Render** | Photorealistic 3D scene | Presentations & demos |
| **Grid** | Operational dashboard | Task management & KPIs |

## Installation Options

### pip (recommended)
```bash
pip install heliacore-nexus-core        # Core platform
pip install heliacore-nexus-core[all]   # Everything (channels, demo, etc.)
```

### Docker
```bash
docker compose up                       # Full stack
docker compose -f docker-compose.demo.yml up  # Demo mode
```

### From source
```bash
git clone https://github.com/heliacore/HeliaCoreNexus
cd HeliaCoreNexus
make dev
```

## API Reference

Full API documentation is available at:
- **Interactive**: `http://localhost:8080/docs` (Swagger UI)
- **Reference**: [docs/api-reference/](docs/api-reference/)

Key endpoints:

```
GET    /v1/agents                    # List registered agents
POST   /v1/tasks                     # Submit a task
POST   /v1/gateway/send/{agent}      # Send message to agent
POST   /v1/collab/sessions           # Create collaboration session
POST   /v1/chat                      # Direct chat with agent
POST   /v1/rag/query                 # Enterprise RAG query (hybrid search)
POST   /v1/rag/upload                # Document ingestion (PDF, DOCX, images)
POST   /v1/rag/temporal              # Timeline & temporal analysis
POST   /v1/channels/{provider}/webhook  # Channel webhook
GET    /health                       # System health
```

## Examples

See the [examples/](examples/) directory for runnable code:

1. [Hello Agent](examples/01-hello-agent/) — Register your first agent
2. [Task Workflow](examples/02-task-workflow/) — Submit and track tasks
3. [Collab Session](examples/03-collab-session/) — Multi-agent discussion
4. [Channel Bot](examples/04-channel-bot/) — Slack bot with agent backend
5. [Custom Adapter](examples/05-custom-adapter/) — Build your own A2A adapter
6. [Full Demo](examples/06-full-demo/) — Complete platform demo

## Configuration

All configuration via environment variables (`HELIACORE_` prefix) or `.env` file:

```env
HELIACORE_MODE=demo              # "full" or "demo"
HELIACORE_HOST=0.0.0.0
HELIACORE_PORT=8080
HELIACORE_CHANNELS_ENABLED=true
HELIACORE_API_KEY=your-secret-key
HELIACORE_PUBLIC_DOMAIN=agents.heliacore.com
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development setup and guidelines.

## License

Apache License 2.0 — See [LICENSE](LICENSE) for details.

---

Built by [Heliacore](https://heliacore.com) — AI Capability Circulation Network for the Inference Era.
