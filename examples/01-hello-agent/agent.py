"""Example 01: Register a simple agent with HeliaCoreNexus.

This is the simplest possible agent — it receives tasks and responds
with a greeting. This demonstrates:
- Agent registration via A2A Protocol
- Task receipt and response
- Health monitoring

Usage:
    pip install heliacore-nexus-core
    python agent.py

The agent will register at http://localhost:8080 and start listening.
"""

from a2a_adapter import BaseA2AAdapter, to_a2a


class HelloAgent(BaseA2AAdapter):
    """A minimal agent that greets the user."""

    @property
    def name(self) -> str:
        return "Hello Agent"

    @property
    def description(self) -> str:
        return "A friendly greeting agent for testing"

    @property
    def skills(self) -> list[dict]:
        return [{"id": "greeting", "name": "Greeting", "description": "Say hello"}]

    async def process(self, message: str, context: dict | None = None) -> str:
        """Process an incoming message and return a response."""
        return f"Hello! You said: {message}. I'm a HeliaCoreNexus agent."


if __name__ == "__main__":
    agent = HelloAgent()
    app = to_a2a(agent)

    import uvicorn

    print("Starting Hello Agent on port 9000...")
    print("Register with: heliacore register 'Hello Agent' http://localhost:9000")
    uvicorn.run(app, host="0.0.0.0", port=9000)
