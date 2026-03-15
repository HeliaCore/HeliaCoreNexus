# Use Case: Multi-Agent Strategy Discussion

Enable a team of AI agents to conduct structured multi-round deliberation,
challenge each other's ideas, and converge on actionable conclusions.

## Scenario

Your team needs to develop a competition proposal strategy. Three agents with
different expertise collaborate over 6 rounds to produce a comprehensive plan.

## Agent Roles

| Agent | Expertise | Contribution |
|-------|-----------|-------------|
| **Mercury** (Lead) | Research & Documentation | Frames the discussion, synthesizes viewpoints |
| **Helios** (Strategy) | Feasibility & Technical | Challenges assumptions, evaluates practicality |
| **Luna** (Narrative) | Storytelling & Persuasion | Refines messaging, ensures audience impact |

## Discussion Flow

```
Round 1 — DIVERGE
  Mercury: Proposes 3 strategic directions
  Helios:  Evaluates feasibility of each, flags risks
  Luna:    Assesses audience appeal and differentiation

Round 2 — CROSS-CHALLENGE
  Mercury: Integrates feedback, narrows to 2 options
  Helios:  "Option A lacks concrete metrics — here's what I'd add..."
  Luna:    "Option B has stronger emotional hook — but needs proof points"

Round 3 — CONVERGE
  Mercury: Proposes unified direction with elements from both
  Helios:  Validates technical claims, suggests demo strategy
  Luna:    Drafts core messaging and tagline options

Round 4 — REFINE
  All three refine details: presentation structure, key metrics, Q&A prep

Round 5 — FINALIZE
  Mercury produces draft deliverables
  Helios & Luna review and suggest final adjustments

Round 6 — CONSENSUS
  Final review, spokesperson (Mercury) produces comprehensive report
```

## API Usage

### 1. Submit the task

```bash
curl -X POST http://localhost:8080/v1/orchestrator/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Competition Proposal Strategy Discussion",
    "description": "Develop a comprehensive strategy for the innovation competition proposal. Agents should discuss, challenge, and converge over 6+ rounds.",
    "complexity": "epic",
    "preferred_agents": ["Mercury", "Helios", "Luna"],
    "tags": ["strategy", "competition", "collaboration"]
  }'
```

### 2. Monitor the session

```bash
# Check active sessions
curl http://localhost:8080/v1/orchestrator/sessions/active

# Get session details with round summaries
curl http://localhost:8080/v1/consensus/collab/sessions/{session_id}
```

### 3. View contributions

```bash
curl http://localhost:8080/v1/orchestrator/sessions/{session_id}/contributions
```

### 4. Get the final report

After all rounds complete, the spokesperson produces a synthesis:

```bash
curl http://localhost:8080/v1/orchestrator/tasks/{task_id}/result
```

## What Makes This Powerful

### Beyond Single-Agent Output

A single agent produces one perspective. A CollabSession produces:

| Aspect | Single Agent | 3-Agent CollabSession |
|--------|-------------|----------------------|
| Perspectives | 1 | 3 (cross-challenged) |
| Blind spots | Undetected | Identified by peers |
| Quality | Initial draft | Refined through 6 rounds |
| Confidence | Self-assessed | Peer-validated |

### Quality Safeguards

- **Minimum rounds**: Ensures sufficient discussion depth
- **Per-round quality monitoring**: Agents producing low-quality responses are flagged
- **Dynamic failure detection**: If an agent goes offline mid-session, the platform reassigns roles and continues
- **Spokesperson quality gate**: Final report must meet minimum length and quality standards
- **Fallback report**: If the spokesperson fails, platform auto-generates from round summaries

## Key Features Demonstrated

| Feature | How It's Used |
|---------|---------------|
| **CollabSession** | Platform drives 6-round deliberation |
| **Role Assignment** | Lead, reviewer, and narrator roles |
| **Quality Monitoring** | Per-round contribution quality check |
| **Failure Recovery** | Agent offline → auto-reassign lead |
| **Round Summaries** | Platform summarizes each round for context |
| **Final Report** | Spokesperson produces comprehensive output |
