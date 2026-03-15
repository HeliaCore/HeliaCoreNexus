"""Example 06: Full platform demonstration.

Demonstrates the complete HeliaCoreNexus workflow:
1. Register multiple agents
2. Submit a task
3. Monitor orchestration
4. Query the knowledge base
5. View results

Usage:
    heliacore demo
    python demo.py
"""

import httpx
import time

NEXUS_URL = "http://localhost:8080"


def check_health():
    """Verify the platform is running."""
    resp = httpx.get(f"{NEXUS_URL}/health")
    health = resp.json()
    print(f"Platform: {health['status']} (v{health['version']}, mode={health['mode']})")
    return health["status"] == "healthy"


def list_agents():
    """List all registered agents."""
    resp = httpx.get(f"{NEXUS_URL}/v1/registry/agents")
    agents = resp.json()
    print(f"\nRegistered Agents ({len(agents)}):")
    for a in agents:
        status = a.get("health", {}).get("status", "unknown")
        print(f"  - {a['name']} ({status}) — {a.get('description', '')[:50]}")
    return agents


def submit_task(title: str, description: str, complexity: str = "standard"):
    """Submit a task and return its ID."""
    resp = httpx.post(
        f"{NEXUS_URL}/v1/orchestrator/tasks",
        json={
            "title": title,
            "description": description,
            "complexity": complexity,
        },
    )
    task = resp.json()
    print(f"\nTask submitted: {task['task_id']}")
    print(f"  Title: {title}")
    print(f"  Phase: {task['phase']}")
    return task["task_id"]


def search_knowledge(query: str):
    """Search the knowledge base."""
    resp = httpx.post(
        f"{NEXUS_URL}/v1/knowledge/search",
        json={"query": query, "top_k": 3, "include_score": True},
    )
    results = resp.json()
    print(f"\nKnowledge Search: '{query}'")
    for r in results.get("results", []):
        score = r.get("score", 0)
        text = r.get("entry", {}).get("value", "")[:80]
        print(f"  [{score:.2f}] {text}...")
    return results


def wait_for_task(task_id: str, timeout: int = 60):
    """Wait for a task to complete."""
    print(f"\nWaiting for task {task_id}...")
    for i in range(timeout // 5):
        resp = httpx.get(f"{NEXUS_URL}/v1/orchestrator/tasks/{task_id}")
        task = resp.json()
        phase = task.get("phase", "unknown")
        print(f"  [{i*5}s] {phase}")
        if phase in ("completed", "failed", "cancelled"):
            return task
        time.sleep(5)
    print("  Timeout")
    return None


def get_stats():
    """Get platform statistics."""
    resp = httpx.get(f"{NEXUS_URL}/v1/registry/stats")
    stats = resp.json()
    print(f"\nPlatform Stats:")
    print(f"  Total agents: {stats.get('total_agents', 0)}")
    print(f"  Healthy: {stats.get('healthy', 0)}")
    print(f"  Down: {stats.get('down', 0)}")


def main():
    print("=" * 60)
    print("  HeliaCoreNexus — Full Platform Demo")
    print("=" * 60)

    # 1. Health check
    if not check_health():
        print("Platform not healthy. Start with: heliacore demo")
        return

    # 2. List agents
    agents = list_agents()

    # 3. Search knowledge
    search_knowledge("product specifications")

    # 4. Submit a task
    task_id = submit_task(
        title="Generate Monthly Report",
        description="Compile and analyze this month's key metrics across all departments",
        complexity="standard",
    )

    # 5. Wait for completion
    result = wait_for_task(task_id)
    if result and result.get("result"):
        print(f"\nResult: {result['result'][:200]}...")

    # 6. Platform stats
    get_stats()

    print("\n" + "=" * 60)
    print("  Demo complete!")
    print("  Dashboard: http://localhost:8080/app/")
    print("  API Docs:  http://localhost:8080/docs")
    print("=" * 60)


if __name__ == "__main__":
    main()
