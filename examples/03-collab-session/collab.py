"""Example 03: Multi-agent collaboration session.

Demonstrates:
- Creating a CollabSession with multiple agents
- Monitoring round-by-round progress
- Retrieving the final consensus report

Usage:
    # Terminal 1: Start HeliaCoreNexus with agents
    heliacore demo

    # Terminal 2: Run this script
    python collab.py
"""

import httpx
import time

NEXUS_URL = "http://localhost:8080"


def create_session():
    """Create a multi-agent collaboration session."""
    response = httpx.post(
        f"{NEXUS_URL}/v1/orchestrator/tasks",
        json={
            "title": "Product Launch Strategy Discussion",
            "description": (
                "Three agents discuss and converge on the best strategy "
                "for launching the new product line in Q2 2026."
            ),
            "complexity": "epic",
            "tags": ["strategy", "collaboration", "product-launch"],
        },
    )
    response.raise_for_status()
    task = response.json()
    print(f"Task created: {task['task_id']}")
    return task["task_id"]


def poll_session(task_id: str):
    """Poll for session progress."""
    print(f"\nPolling task {task_id} for progress...")
    for i in range(60):
        response = httpx.get(f"{NEXUS_URL}/v1/orchestrator/tasks/{task_id}")
        task = response.json()
        phase = task.get("phase", "unknown")
        print(f"  [{i*5}s] Phase: {phase}")

        if phase in ("completed", "failed", "cancelled"):
            print(f"\nFinal phase: {phase}")
            if task.get("result"):
                print(f"Result preview: {task['result'][:300]}...")
            return task

        time.sleep(5)

    print("Timeout — task still in progress")
    return None


if __name__ == "__main__":
    task_id = create_session()
    poll_session(task_id)
