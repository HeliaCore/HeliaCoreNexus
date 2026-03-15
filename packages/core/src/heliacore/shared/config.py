"""Unified HeliaCoreNexus configuration.

Composes NexusConfig + AgentVerse settings into a single Pydantic Settings class.
All settings can be overridden via environment variables with HELIACORE_ prefix.
"""

from __future__ import annotations

from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings


class ChannelConfig(BaseSettings):
    """Configuration for a single channel adapter."""

    provider: str  # "teams" | "slack" | "line" | "google" | "mock"
    enabled: bool = False
    # Provider-specific credentials (loaded from env or secrets)
    credentials: dict = Field(default_factory=dict)


class HeliaCoreConfig(BaseSettings):
    """Unified HeliaCoreNexus configuration."""

    model_config = {"env_prefix": "HELIACORE_", "env_nested_delimiter": "__"}

    # --- Platform Mode ---
    mode: Literal["full", "demo"] = "demo"
    # "full": Real Nexus + real LLM + real agents
    # "demo": MockNexus + scripted responses + pre-configured agents

    # --- Server ---
    host: str = "0.0.0.0"
    port: int = 8080
    workers: int = 1
    log_level: str = "info"

    # --- Nexus Backend (only used in "full" mode) ---
    nexus_url: str = "http://localhost:8080"
    # When mode="full", Nexus routers are mounted in-process

    # --- AgentVerse Frontend ---
    frontend_enabled: bool = True
    frontend_dir: str = ""  # Auto-detected from package if empty

    # --- AgentVerse Backend ---
    agentverse_mock_mode: bool = True
    agentverse_ws_batch_interval_ms: int = 100

    # --- Channels ---
    channels_enabled: bool = False
    channels: list[ChannelConfig] = Field(default_factory=list)

    # --- Demo Sandbox ---
    demo_sandbox_ttl_hours: int = 72
    demo_max_sandboxes: int = 50
    demo_rate_limit_rpm: int = 30

    # --- Security ---
    api_key: str = ""  # Master API key (empty = no auth in demo mode)
    cors_origins: list[str] = Field(
        default_factory=lambda: ["https://agents.heliacore.com", "http://localhost:3000"]
    )

    # --- External Domain ---
    public_domain: str = "agents.heliacore.com"
