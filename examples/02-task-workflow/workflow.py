"""Example 02: Submit a task and track its lifecycle.

Demonstrates:
- Task submission to the Orchestrator
- Real-time event streaming (SSE)
- Task result retrieval

Usage:
    # Terminal 1: Start HeliaCoreNexus
    heliacore demo

    # Terminal 2: Run this script
    python workflow.py
"""

import httpx
import json
import sys

NEXUS_URL = "http://localhost:8080"


def submit_task():
    """Submit a task to the orchestrator."""
    response = httpx.post(
        f"{NEXUS_URL}/v1/orchestrator/tasks",
        json={
            "title": "Analyze Q1 sales trends",
            "description": "Review Q1 2026 sales data, identify top performers and areas for improvement",
            "complexity": "standard",
            "tags": ["analysis", "sales", "quarterly"],
        },
    )
    response.raise_for_status()
    task = response.json()
    print(f"Task submitted: {task['task_id']}")
    print(f"  Phase: {task['phase']}")
    return task["task_id"]


def monitor_events(task_id: str):
    """Stream task lifecycle events via SSE."""
    print(f"\nMonitoring events for {task_id}...")
    print("(Press Ctrl+C to stop)\n")

    with httpx.stream(
        "GET",
        f"{NEXUS_URL}/v1/orchestrator/events",
        headers={"Accept": "text/event-stream"},
        timeout=120,
    ) as response:
        for line in response.iter_lines():
            if not line.startswith("data: "):
                continue
            event = json.loads(line[6:])
            if event.get("task_id") == task_id:
                print(f"  [{event['event']}] {event.get('task', {}).get('phase', '')}")
                if event["event"] in ("task.completed", "task.failed"):
                    return event


def get_result(task_id: str):
    """Retrieve the task result."""
    response = httpx.get(f"{NEXUS_URL}/v1/orchestrator/tasks/{task_id}")
    response.raise_for_status()
    task = response.json()
    print(f"\nTask Result:")
    print(f"  Phase: {task['phase']}")
    if task.get("result"):
        print(f"  Output: {task['result'][:200]}...")
    return task


if __name__ == "__main__":
    task_id = submit_task()
    try:
        monitor_events(task_id)
    except KeyboardInterrupt:
        print("\nStopped monitoring.")
    get_result(task_id)
