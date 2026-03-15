# HeliaCoreNexus — Architecture & Implementation Plan

> **Project**: HeliaCoreNexus — Enterprise AI Digital Workforce Platform
> **Version**: 0.1.0
> **Date**: 2026-03-15
> **Authors**: Heliacore Team
> **Repository**: github.com/heliacore/HeliaCoreNexus (public)
> **Domain**: agents.heliacore.com

---

## 1. Overview

HeliaCoreNexus is a unified platform that packages the internal Nexus A2A multi-agent
orchestration engine with an enterprise-ready customer-facing layer, including:

- **Multi-agent orchestration** (A2A Protocol, task lifecycle, CollabSession)
- **3D visualization dashboard** (AgentVerse — Lore/Render/Grid modes)
- **Enterprise messaging integration** (Teams, Slack, LINE, Google Workspace)
- **Demo sandbox** for customer evaluation without infrastructure setup

Two distribution variants ship from the same codebase:

| Variant | Audience | Mode | Dependencies |
|---------|----------|------|-------------|
| **Version A (Internal)** | Internal team, enterprise deployment | Full Nexus + real LLM + agents | NATS, PostgreSQL, LLM backends |
| **Version B (External)** | Customers, demos, evaluation | Mock Nexus + channel adapters | None (fully in-memory) |

---

## 2. Public GitHub Repository Structure

```
HeliaCoreNexus/
|
|-- README.md                           # Public-facing intro + quick start
|-- LICENSE                             # Apache-2.0
|-- pyproject.toml                      # Workspace root (uv workspaces)
|-- uv.lock
|-- Makefile                            # make dev, make build, make test, make docs
|-- CHANGELOG.md
|-- CONTRIBUTING.md
|-- .github/
|   |-- workflows/
|   |   |-- ci.yml                      # Lint + test + build on PR
|   |   |-- release.yml                 # Build + publish on tag
|   |   `-- docs.yml                    # Build + deploy API docs
|   `-- ISSUE_TEMPLATE/
|       |-- bug_report.md
|       `-- feature_request.md
|
|-- packages/
|   |-- core/                           # heliacore-nexus-core (pip installable)
|   |   |-- pyproject.toml
|   |   |-- src/heliacore/
|   |   |   |-- __init__.py             # Public API: from heliacore import NexusPlatform
|   |   |   |-- a2a_adapter/            # Vendored from a2a-adapter/a2a_adapter
|   |   |   |-- nexus/                  # Vendored from a2a-adapter/nexus
|   |   |   |-- agentverse/             # Vendored from AgentVerse/backend/app
|   |   |   |-- shared/
|   |   |   |   |-- config.py           # HeliaCoreConfig (composes NexusConfig + AgentVerse)
|   |   |   |   |-- server.py           # Unified create_app() — single FastAPI
|   |   |   |   |-- health.py           # Combined /health endpoint
|   |   |   |   `-- version.py          # Single version source
|   |   |   `-- cli.py                  # heliacore serve | demo | register | list
|   |   |-- tests/
|   |   `-- static/agentverse/          # Built frontend assets (Vite dist)
|   |
|   |-- channels/                       # heliacore-channels (optional)
|   |   |-- pyproject.toml
|   |   |-- src/heliacore_channels/
|   |   |   |-- __init__.py
|   |   |   |-- base.py                 # AbstractChannelAdapter interface
|   |   |   |-- models.py              # ChannelMessage, ChannelUser, ChannelResponse
|   |   |   |-- router.py             # /v1/channels/{provider}/webhook
|   |   |   |-- registry.py           # Channel adapter discover + load
|   |   |   |-- teams/adapter.py      # Microsoft Teams (Bot Framework)
|   |   |   |-- slack/adapter.py      # Slack (Events API + Socket Mode)
|   |   |   |-- line/adapter.py       # LINE (Messaging API)
|   |   |   |-- google/adapter.py     # Google Workspace (Chat API)
|   |   |   `-- mock/adapter.py       # MockChannelAdapter (for demos)
|   |   `-- tests/
|   |
|   |-- demo/                           # heliacore-demo (demo engine)
|   |   |-- pyproject.toml
|   |   |-- src/heliacore_demo/
|   |   |   |-- mock_nexus.py          # Lightweight mock Nexus (in-memory)
|   |   |   |-- scenario_engine.py     # Server-side scenario playback
|   |   |   |-- scenarios/             # Pre-built demo scenarios
|   |   |   |   |-- it_helpdesk.py     # IT Service Desk (VPN/account recovery)
|   |   |   |   |-- export_inquiry.py  # Export quotation workflow
|   |   |   |   `-- collab_session.py  # Multi-agent discussion
|   |   |   |-- tenant.py             # Per-tenant sandbox isolation
|   |   |   |-- sandbox.py            # Sandbox lifecycle (create/reset/teardown)
|   |   |   `-- api.py                # /demo/start, /demo/status, /demo/reset
|   |   `-- tests/
|   |
|   `-- installer/                      # heliacore-installer (cross-platform)
|       |-- pyproject.toml
|       |-- src/heliacore_installer/
|       |   |-- cli.py                 # heliacore-setup install/configure/start
|       |   |-- platform_detect.py     # Win/Linux/macOS detection
|       |   |-- docker_setup.py        # Docker Compose orchestration
|       |   `-- standalone.py          # venv + process manager
|       `-- build/                     # PyInstaller build scripts per platform
|
|-- frontend/                           # AgentVerse React Frontend
|   |-- package.json
|   |-- vite.config.ts
|   |-- src/                           # Full AgentVerse frontend
|   |   |-- features/demo/            # Demo scenario engine (client-side)
|   |   `-- features/channels/        # Channel status UI panel (NEW)
|   `-- dist/                          # -> copied to packages/core/static/agentverse/
|
|-- deploy/
|   |-- docker/
|   |   |-- Dockerfile.core           # Full stack (Nexus + AgentVerse + channels)
|   |   |-- Dockerfile.demo           # Demo-only (mock + channels + static)
|   |   `-- nginx/nginx.conf          # Reverse proxy for agents.heliacore.com
|   |-- docker-compose.yml            # Full stack
|   |-- docker-compose.demo.yml       # Demo-only
|   `-- systemd/
|       |-- heliacore.service
|       `-- heliacore-demo.service
|
|-- docs/                               # *** PUBLIC DOCUMENTATION ***
|   |-- index.md                       # Documentation home
|   |-- getting-started/
|   |   |-- quickstart.md             # 5-minute quickstart
|   |   |-- installation.md           # All installation methods
|   |   `-- first-agent.md            # Register your first agent
|   |
|   |-- architecture/
|   |   |-- overview.md               # System architecture overview
|   |   |-- seven-layers.md           # L1-L7 architecture explanation
|   |   |-- task-lifecycle.md         # 8-phase task state machine
|   |   |-- collab-session.md         # CollabSession protocol
|   |   `-- llm-gateway.md            # Multi-model routing
|   |
|   |-- api-reference/
|   |   |-- overview.md               # API design principles + auth
|   |   |-- registry.md               # Agent Registry API
|   |   |-- gateway.md                # A2A Gateway API
|   |   |-- orchestrator.md           # Task Orchestrator API
|   |   |-- consensus.md              # Consensus & CollabSession API
|   |   |-- channels.md               # Channel Adapters API
|   |   |-- llm.md                    # LLM Gateway API
|   |   |-- demo.md                   # Demo Sandbox API
|   |   `-- websocket.md              # WebSocket real-time protocol
|   |
|   |-- use-cases/                      # *** PRACTICAL USE CASE GUIDES ***
|   |   |-- it-helpdesk.md            # IT Service Desk automation
|   |   |-- export-quotation.md       # Export inquiry to quotation workflow
|   |   |-- customer-service.md       # AI-powered customer service
|   |   |-- document-review.md        # Multi-agent document review
|   |   |-- knowledge-assistant.md    # Enterprise knowledge Q&A
|   |   `-- custom-workflow.md        # Build your own workflow
|   |
|   |-- channel-setup/
|   |   |-- teams.md                  # Microsoft Teams integration guide
|   |   |-- slack.md                  # Slack integration guide
|   |   |-- line.md                   # LINE integration guide
|   |   `-- google.md                 # Google Workspace integration guide
|   |
|   |-- deployment/
|   |   |-- docker.md                 # Docker deployment
|   |   |-- cloud.md                  # Cloud deployment (Fly.io, Railway)
|   |   |-- on-premise.md            # On-premise deployment
|   |   `-- security.md              # Security best practices
|   |
|   `-- agentverse/
|       |-- overview.md               # AgentVerse 3D visualization
|       |-- lore-mode.md              # 2.5D isometric office
|       |-- render-mode.md            # 3D realistic scene
|       `-- grid-mode.md              # Task dashboard
|
|-- examples/                           # *** RUNNABLE EXAMPLES ***
|   |-- 01-hello-agent/               # Minimal agent registration
|   |   |-- agent.py
|   |   `-- README.md
|   |-- 02-task-workflow/             # Submit + dispatch + complete task
|   |   |-- workflow.py
|   |   `-- README.md
|   |-- 03-collab-session/            # Multi-agent discussion
|   |   |-- collab.py
|   |   `-- README.md
|   |-- 04-channel-bot/               # Slack bot with agent backend
|   |   |-- bot.py
|   |   `-- README.md
|   |-- 05-custom-adapter/           # Build your own A2A adapter
|   |   |-- my_adapter.py
|   |   `-- README.md
|   `-- 06-full-demo/                 # Complete demo with all features
|       |-- demo.py
|       `-- README.md
|
`-- scripts/
    |-- build-frontend.sh             # npm run build + copy to static
    |-- build-package.sh              # Build all Python packages
    |-- dev.sh                        # Start full dev environment
    |-- release.sh                    # Tag + build + publish
    `-- generate-api-docs.sh          # Auto-generate OpenAPI -> markdown
```

---

## 3. API Design (agents.heliacore.com)

### 3.1 Public API Endpoints

All endpoints require `Authorization: Bearer <api_key>` except `/health` and `/docs`.

#### Agent Registry

```
GET    /v1/agents                     # List all registered agents
GET    /v1/agents/{id}                # Get agent details
POST   /v1/agents                     # Register a new agent
PUT    /v1/agents/{id}                # Update agent info
DELETE /v1/agents/{id}                # Deregister agent
GET    /v1/agents/{id}/health         # Agent health status
GET    /v1/agents/search?skill=...    # Search agents by skill
```

#### A2A Gateway

```
POST   /v1/gateway/send               # Send A2A message to agent
POST   /v1/gateway/send/{agent_name}  # Send to agent by name
GET    /v1/gateway/health             # Gateway health
```

#### Task Orchestrator

```
POST   /v1/tasks                      # Submit new task
GET    /v1/tasks                      # List tasks (filtered)
GET    /v1/tasks/{id}                 # Get task detail
POST   /v1/tasks/{id}/confirm         # Confirm task scope (Human-in-the-Loop)
POST   /v1/tasks/{id}/cancel          # Cancel task
GET    /v1/tasks/{id}/result          # Get task result
```

#### Consensus & CollabSession

```
POST   /v1/collab/sessions            # Create collaboration session
GET    /v1/collab/sessions            # List sessions
GET    /v1/collab/sessions/{id}       # Session detail + round summaries
GET    /v1/collab/sessions/{id}/contributions  # All contributions
POST   /v1/collab/sessions/{id}/abort # Abort session
```

#### Channel Adapters

```
POST   /v1/channels/{provider}/webhook  # Inbound webhook (Teams/Slack/LINE/Google)
GET    /v1/channels                      # List configured channels
POST   /v1/channels/{provider}/configure # Configure channel credentials
GET    /v1/channels/{provider}/status    # Channel health status
```

#### LLM Gateway

```
POST   /v1/llm/chat                   # Chat completion via LLM Gateway
GET    /v1/llm/health                 # LLM backend health
GET    /v1/llm/models                 # Available models
```

#### Demo Sandbox

```
POST   /v1/demo/start                 # Create demo sandbox -> tenant_id + api_key
GET    /v1/demo/{tenant_id}/status    # Sandbox status
POST   /v1/demo/{tenant_id}/reset     # Reset to initial state
DELETE /v1/demo/{tenant_id}           # Teardown sandbox
POST   /v1/demo/{tenant_id}/scenario  # Load and play a demo scenario
```

#### Direct Chat (simplified consumer API)

```
POST   /v1/chat                       # Send message -> get agent response
POST   /v1/chat/stream                # Streaming response (SSE)
```

#### System

```
GET    /health                        # System health check (no auth)
GET    /v1/version                    # Platform version
GET    /docs                          # Interactive API docs (Swagger)
GET    /redoc                         # ReDoc API documentation
WS     /ws                            # WebSocket for real-time updates
```

### 3.2 Authentication

| Context | Method | Details |
|---------|--------|---------|
| Internal (Version A) | API Key + trust_loopback | Existing Nexus RBAC |
| External (Version B) | Bearer token | Per-sandbox short-lived key (72hr) |
| Channel webhooks | Platform-specific | HMAC signature (Slack/LINE), Azure AD (Teams) |
| WebSocket | Token in query param | `ws://host/ws?token=xxx` |

### 3.3 Rate Limiting (Version B)

| Tier | Requests/min | Concurrent tasks | Sandbox TTL |
|------|:------------:|:-----------------:|:-----------:|
| Demo (free) | 30 | 3 | 72 hours |
| Trial | 120 | 10 | 30 days |
| Enterprise | Unlimited | Unlimited | Permanent |

---

## 4. Practical Use Case Guides (docs/use-cases/)

### 4.1 IT Service Desk Automation (it-helpdesk.md)

**Scenario**: Employee cannot access VPN, raises a ticket.

```
Employee (via Teams/Slack)
  -> "I can't connect to VPN, keeps saying authentication failed"
  -> Channel Adapter receives message
  -> Task Orchestrator creates task (complexity: SIMPLE)
  -> Coordinator assigns to IT-Helpdesk Agent
  -> Agent checks:
     1. Account status (locked? expired?)
     2. VPN config version
     3. Recent password change
  -> Agent response: "Your account was locked after 5 failed attempts.
     I've unlocked it. Please try again with your current password."
  -> If unresolved: escalate to human IT staff (Human-in-the-Loop)

Key features demonstrated:
- Enterprise messaging integration (Teams/Slack)
- Automatic task creation and routing
- Knowledge retrieval (IT runbooks)
- Human escalation path
- Full audit trail
```

### 4.2 Export Quotation Workflow (export-quotation.md)

**Scenario**: German customer emails requesting quotation for M8 bolts.

```
5 Digital Employees collaborate in pipeline:
  1. Inquiry Reception Agent -> parse email, extract specs
  2. Specification Matching Agent -> search product catalog, match DIN standards
  3. Quotation Draft Agent -> generate FOB quotation, currency conversion
  4. Multilingual Reply Agent -> draft English/German business letter
  5. Customer Follow-up Agent -> create CRM record, set 3-day reminder

Result: 4 hours -> 8 minutes, with 3 human approval checkpoints.

Key features demonstrated:
- Multi-agent pipeline orchestration
- 10-stage hybrid RAG (product catalog search)
- Judge LLM quality gate
- Human-in-the-Loop (scope confirm, quote review, send approval)
- Task Responsibility Matrix (green/yellow/red governance)
```

### 4.3 Multi-Agent Strategy Discussion (collab-session.md)

**Scenario**: Team needs to brainstorm competition proposal strategy.

```
CollabSession with 3 agents:
  - Mercury (Lead): Research & document expertise
  - Helios (Reviewer): Strategy & feasibility analysis
  - Luna (Narrator): Storytelling & persuasion

6-round deliberation:
  R1: Divergent brainstorming (each proposes directions)
  R2: Cross-challenge (review others' proposals)
  R3: Converge on core positioning
  R4: Finalize key decisions
  R5: Draft deliverables
  R6: Final review and consensus

Key features demonstrated:
- CollabSession deliberation mode
- Platform-driven session driver
- Dynamic participant failure detection
- Spokesperson report + quality gate
- Round summary carry-forward
```

### 4.4 Customer Service Automation (customer-service.md)

**Scenario**: Customer contacts via LINE about order status.

```
Customer (via LINE): "Where is my order #12345?"
  -> LINE webhook -> Channel Adapter
  -> Task Orchestrator: SIMPLE task
  -> Customer Service Agent:
     1. Look up order in knowledge base
     2. Check shipping status
     3. Compose friendly reply with tracking link
  -> Response sent back via LINE Flex Message

Key features demonstrated:
- LINE channel integration
- Rich message formatting (Flex Messages)
- Knowledge base search
- Automatic response without human intervention (low-risk)
```

### 4.5 Document Review Workflow (document-review.md)

**Scenario**: Legal contract needs multi-perspective review.

```
CollabSession in deliberation mode:
  - Legal Agent: compliance & risk clauses
  - Finance Agent: payment terms & penalties
  - Technical Agent: scope of work & deliverables

Each agent reviews the document from their expertise.
Judge LLM scores the review quality.
Human makes final decision.

Key features demonstrated:
- CollabSession with specialized agents
- Judge LLM quality scoring
- Human-in-the-Loop final approval
- Structured output (review checklist)
```

### 4.6 Build Your Own Workflow (custom-workflow.md)

Step-by-step guide showing how to:

```python
from heliacore import NexusPlatform, A2AAdapter

# 1. Create your agent
class MyAgent(A2AAdapter):
    async def handle_task(self, task):
        result = await self.llm.chat(task.instruction)
        return result

# 2. Register with HeliaCoreNexus
platform = NexusPlatform(url="https://agents.heliacore.com")
platform.register(MyAgent(name="my-agent", skills=["data-analysis"]))

# 3. Submit a task
task = await platform.submit_task(
    instruction="Analyze Q1 sales data and identify trends",
    assignee="my-agent",
)

# 4. Get result
result = await platform.get_result(task.task_id)
print(result.output)
```

---

## 5. Channel Adapter Architecture

### 5.1 Message Flow

```
Enterprise User
  |
  v
[Teams / Slack / LINE / Google Workspace]
  |
  | Platform-specific webhook (HTTPS POST)
  v
agents.heliacore.com/v1/channels/{provider}/webhook
  |
  | 1. Verify signature (platform-specific)
  | 2. Parse to ChannelMessage (unified format)
  | 3. Resolve tenant context
  v
ChannelRouter
  |
  | Route to Nexus Gateway (or MockNexus for demo)
  v
Nexus A2A Gateway -> Agent(s) -> Response
  |
  | Format response for platform
  v
[Adaptive Card / Block Kit / Flex Message / Card]
  |
  v
Enterprise User sees rich response
```

### 5.2 AbstractChannelAdapter Interface

```python
class AbstractChannelAdapter(ABC):
    provider: str  # "teams" | "slack" | "line" | "google"

    @abstractmethod
    async def verify_request(self, request: Request) -> bool:
        """Verify webhook authenticity (HMAC, Azure AD, etc.)"""

    @abstractmethod
    async def parse_message(self, request: Request) -> ChannelMessage:
        """Parse platform-specific payload to unified ChannelMessage"""

    @abstractmethod
    async def send_response(self, channel_id: str, response: AgentResponse) -> bool:
        """Send agent response back to channel in platform-native format"""

    @abstractmethod
    def format_rich_message(self, text: str, artifacts: list[dict]) -> dict:
        """Format response as Adaptive Card / Block Kit / Flex Message"""
```

### 5.3 Unified ChannelMessage Model

```python
class ChannelMessage(BaseModel):
    provider: str              # "teams" | "slack" | "line" | "google"
    channel_id: str            # Platform-specific channel/conversation ID
    user_id: str               # Platform-specific user ID
    user_name: str             # Display name
    text: str                  # Message content
    attachments: list[Attachment] = []
    metadata: dict = {}        # Platform-specific extras
    tenant_id: str | None      # HeliaCoreNexus tenant
    timestamp: datetime
```

---

## 6. Demo Sandbox Architecture

### 6.1 Sandbox Lifecycle

```
POST /v1/demo/start
  -> Generate tenant_id + api_key
  -> Spin up MockNexus with pre-configured agents
  -> Return { tenant_id, api_key, dashboard_url, expires_at }

Customer uses api_key for all subsequent calls.
Dashboard at agents.heliacore.com/app/?tenant={tenant_id}

After 72 hours: auto-cleanup.
```

### 6.2 Pre-configured Demo Agents

| Agent | Role | Skills |
|-------|------|--------|
| Atlas | Task Coordinator | orchestration, planning |
| Nova | Customer Service | conversation, FAQ, CRM |
| Sage | Knowledge Expert | search, analysis, RAG |
| Forge | Document Creator | writing, formatting, translation |
| Sentinel | Quality Reviewer | review, compliance, scoring |

### 6.3 Mock vs Live Mode

```python
class HeliaCoreConfig:
    mode: Literal["full", "demo"] = "demo"
    # "full": Real Nexus + real LLM + real agents
    # "demo": MockNexus + scripted responses + pre-configured agents
```

---

## 7. Implementation Phases

### Phase 1: Scaffolding + Core Integration (Week 1-2)
- Create monorepo with uv workspaces
- Vendor a2a_adapter + nexus + agentverse into packages/core
- Unified create_app() + HeliaCoreConfig
- Unified CLI (heliacore serve/demo)
- Basic tests passing

### Phase 2: Frontend Integration (Week 2)
- Integrate AgentVerse frontend
- Build pipeline (Vite -> static assets)
- SPA serving from unified backend
- Dev proxy configuration

### Phase 3: Channel Adapters (Week 3-4)
- AbstractChannelAdapter + ChannelMessage models
- MockChannelAdapter (demo mode)
- Slack adapter (real integration)
- Teams adapter (real integration)
- LINE adapter (real integration)
- Google Workspace adapter (real integration)
- Channel router + webhook endpoints

### Phase 4: Demo Engine (Week 4-5)
- MockNexus (reuse InMemory stores)
- Scenario engine + pre-built scenarios
- Sandbox manager with tenant isolation
- Demo API endpoints
- Auto-expiry cleanup

### Phase 5: Public Documentation (Week 5-6)
- README.md with badges, quickstart
- API Reference (auto-generated from OpenAPI + manual enrichment)
- 6 use case guides with code examples
- Channel setup guides (4 platforms)
- Architecture deep-dive docs
- Runnable examples (examples/ directory)

### Phase 6: Deployment + Release (Week 6)
- Docker images (core + demo)
- nginx config for agents.heliacore.com
- GitHub Actions CI/CD
- PyPI publish workflow
- Cross-platform installer binaries
- Public repo launch

---

## 8. Key Technical Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Monorepo tool | uv workspaces | Already using uv, native workspace support |
| Package vendoring | git subtree | Pull upstream changes, single-repo DX |
| Server architecture | Single FastAPI | No inter-service overhead, feature-toggled modules |
| Frontend serving | Static files in package | pip install includes working UI, no Node.js needed |
| Mock backend | Reuse InMemory stores | API-compatible, zero external deps |
| Channel auth | Per-platform native | Cannot unify Teams/Slack/LINE auth mechanisms |
| Demo isolation | In-memory per-tenant | Simple, no database, auto-garbage-collected |
| API docs | OpenAPI auto-gen + MkDocs | Swagger for interactive, MkDocs for narrative |
| CI/CD | GitHub Actions | Public repo standard |

---

## 9. Public README.md Outline

```markdown
# HeliaCoreNexus

> Enterprise AI Digital Workforce Platform — Orchestrate, Govern, and Visualize
> your AI agent teams with enterprise-grade security and Human-in-the-Loop control.

## Features
- Multi-agent orchestration via A2A Protocol
- 8-phase task lifecycle with human approval checkpoints
- CollabSession: multi-agent deliberation with quality gates
- 3D visualization dashboard (AgentVerse)
- Enterprise messaging: Teams, Slack, LINE, Google Workspace
- LLM Gateway with multi-model routing and failover
- RBAC, audit logging, PII protection

## Quick Start
pip install heliacore-nexus-core
heliacore demo  # Start demo mode with mock agents

## Documentation
docs.heliacore.com or docs/ directory

## License
Apache-2.0
```
