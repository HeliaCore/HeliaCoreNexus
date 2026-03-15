# Use Case: Multi-Agent Document Review

Multiple AI agents review a document from different professional perspectives,
ensuring comprehensive coverage that no single reviewer could achieve.

## Scenario

A vendor contract needs review before signing. Three specialist agents each
examine it from their domain expertise.

## Agent Roles

| Agent | Perspective | Focus Areas |
|-------|-------------|-------------|
| **Legal Agent** | Compliance & Risk | Liability clauses, termination terms, IP ownership |
| **Finance Agent** | Financial Impact | Payment terms, penalties, cost structure |
| **Technical Agent** | Deliverables | Scope of work, SLAs, acceptance criteria |

## Workflow

```
Document uploaded to Knowledge Base
  │
  ▼
CollabSession created (type: "review")
  │  max_rounds: 4, min_rounds: 2
  │  participants: [legal, finance, technical]
  ▼
Round 1 — Independent Review
  │  Legal:     "Clause 5.3 has unlimited liability — unacceptable"
  │  Finance:   "Payment terms are Net-60, our standard is Net-30"
  │  Technical: "SLA of 99.5% is below industry standard 99.9%"
  ▼
Round 2 — Cross-Review
  │  Legal:     Reviews finance concerns: "Payment terms affect cash flow risk"
  │  Finance:   Reviews legal concerns: "Unlimited liability = uncapped financial exposure"
  │  Technical: Reviews both: "If SLA drops, penalty clause matters more"
  ▼
Round 3 — Risk Prioritization
  │  All agents rank issues by severity
  │  Platform summarizes: 3 critical, 5 moderate, 2 minor issues
  ▼
Round 4 — Recommendation
  │  Consensus: "Do not sign without amendments to clauses 5.3, 8.1, and Schedule B"
  │  Spokesperson produces structured review report
  ▼
Human Decision
  │  Manager reviews the AI analysis
  │  Decides: Negotiate / Accept / Reject
```

## API Usage

### 1. Upload the document

```bash
curl -X POST http://localhost:8080/v1/files/contracts \
  -F "file=@vendor_contract.pdf" \
  -F "category=contract-review" \
  -F "tags=vendor,q2-2026"
```

### 2. Index for knowledge search

```bash
curl -X POST http://localhost:8080/v1/knowledge/ingest \
  -H "Content-Type: application/json" \
  -d '{
    "file_id": "f8a2c3d1-...",
    "namespace": "contracts",
    "extract_entities": true
  }'
```

### 3. Submit review task

```bash
curl -X POST http://localhost:8080/v1/orchestrator/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Review Vendor Contract — Acme Corp",
    "description": "Multi-perspective review of vendor contract. Check legal, financial, and technical aspects.",
    "complexity": "complex",
    "preferred_agents": ["Legal Agent", "Finance Agent", "Technical Agent"],
    "tags": ["contract", "review"]
  }'
```

### 4. Get structured review

```bash
curl http://localhost:8080/v1/orchestrator/tasks/{task_id}/result
```

**Result format:**

```json
{
  "summary": "Contract requires amendments before signing",
  "risk_level": "high",
  "issues": [
    {
      "severity": "critical",
      "clause": "5.3",
      "title": "Unlimited liability exposure",
      "perspective": "legal",
      "recommendation": "Cap liability at 2x annual contract value"
    },
    {
      "severity": "critical",
      "clause": "8.1",
      "title": "Payment terms unfavorable",
      "perspective": "finance",
      "recommendation": "Negotiate to Net-30 with 2% early payment discount"
    }
  ],
  "recommendation": "Do not sign without amendments",
  "reviewed_by": ["Legal Agent", "Finance Agent", "Technical Agent"],
  "rounds_completed": 4
}
```

## Key Features Demonstrated

| Feature | How It's Used |
|---------|---------------|
| **Multi-Agent Review** | 3 specialists, 4 rounds of deliberation |
| **Document Ingestion** | PDF upload → knowledge base indexing |
| **Cross-Review** | Each agent reviews others' findings |
| **Risk Scoring** | Issues ranked by severity |
| **Structured Output** | Machine-readable review report |
| **Human Final Decision** | AI recommends, human decides |
