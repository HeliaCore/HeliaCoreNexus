"""Example 05: Build a custom A2A adapter.

Demonstrates:
- Creating a custom adapter with specific skills
- Implementing streaming responses
- Metadata and skill declarations

Usage:
    heliacore demo
    python my_adapter.py
"""

from a2a_adapter import BaseA2AAdapter, AdapterMetadata, serve_agent
from typing import AsyncIterator


class WeatherAgent(BaseA2AAdapter):
    """A custom agent that provides weather information.

    This demonstrates how to build a domain-specific agent
    with skills, streaming, and proper metadata.
    """

    def get_metadata(self) -> AdapterMetadata:
        return AdapterMetadata(
            name="Weather Agent",
            description="Provides weather forecasts and climate data analysis",
            version="1.0.0",
            skills=[
                {
                    "id": "weather-forecast",
                    "name": "Weather Forecast",
                    "description": "Get weather forecast for a location",
                    "tags": ["weather", "forecast"],
                    "examples": ["What's the weather in Tokyo?", "Will it rain tomorrow in London?"],
                },
                {
                    "id": "climate-analysis",
                    "name": "Climate Analysis",
                    "description": "Analyze climate trends for a region",
                    "tags": ["climate", "analysis", "trends"],
                },
            ],
            input_modes=["text"],
            output_modes=["text"],
            streaming=True,
        )

    async def invoke(self, user_input: str, context_id: str | None = None, **kwargs) -> str:
        """Process a weather query and return the result."""
        # In production, call a weather API here
        return (
            f"Weather report for your query: '{user_input}'\n\n"
            f"Current conditions: Partly cloudy, 22°C\n"
            f"Forecast: Clear skies expected tomorrow\n"
            f"Humidity: 65%\n"
            f"Wind: 12 km/h NW"
        )

    async def stream(self, user_input: str, context_id: str | None = None, **kwargs) -> AsyncIterator[str]:
        """Stream weather data token by token."""
        import asyncio

        chunks = [
            "Checking weather data",
            "...\n\n",
            f"**Query**: {user_input}\n\n",
            "**Current**: Partly cloudy, 22°C\n",
            "**Tomorrow**: Clear skies, 25°C\n",
            "**Humidity**: 65%\n",
            "**Wind**: 12 km/h NW",
        ]
        for chunk in chunks:
            yield chunk
            await asyncio.sleep(0.3)


if __name__ == "__main__":
    agent = WeatherAgent()
    print(f"Starting {agent.get_metadata().name}...")
    print(f"Skills: {[s['name'] for s in agent.get_metadata().skills]}")
    print(f"Streaming: {agent.get_metadata().streaming}")
    serve_agent(agent, port=9000, nexus_url="http://localhost:8080")
