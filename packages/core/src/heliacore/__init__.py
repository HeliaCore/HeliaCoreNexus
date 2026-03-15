"""
HeliaCoreNexus — Enterprise AI Digital Workforce Platform

Orchestrate, govern, and visualize your AI agent teams with enterprise-grade
security and Human-in-the-Loop control.

Quick Start:
    from heliacore import NexusPlatform

    platform = NexusPlatform(url="https://agents.heliacore.com")
    platform.register(my_agent)
"""

__version__ = "0.1.0"

from heliacore.shared.version import VERSION as __version__  # noqa: F811


def NexusPlatform(url: str = "http://localhost:8080", api_key: str | None = None):
    """Create a client connection to a HeliaCoreNexus platform instance."""
    from heliacore.shared.client import PlatformClient

    return PlatformClient(url=url, api_key=api_key)
