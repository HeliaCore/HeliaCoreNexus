"""Unified message models for all channel adapters."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class Attachment(BaseModel):
    """File or media attachment."""

    filename: str
    content_type: str = "application/octet-stream"
    url: str | None = None
    data: bytes | None = None
    size_bytes: int = 0


class ChannelMessage(BaseModel):
    """Unified inbound message from any enterprise messaging platform.

    All platform-specific webhook payloads are normalized to this format
    before being routed to the Nexus A2A Gateway.
    """

    provider: str  # "teams" | "slack" | "line" | "google"
    channel_id: str  # Platform-specific channel/conversation ID
    user_id: str  # Platform-specific user ID
    user_name: str  # Display name
    text: str  # Message content (plain text)
    attachments: list[Attachment] = Field(default_factory=list)
    metadata: dict = Field(default_factory=dict)  # Platform-specific extras
    tenant_id: str | None = None  # HeliaCoreNexus tenant
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    reply_to: str | None = None  # Thread/reply context ID


class ChannelResponse(BaseModel):
    """Response to send back to a messaging channel."""

    text: str  # Plain text fallback
    rich_content: dict | None = None  # Platform-native rich message
    artifacts: list[dict] = Field(default_factory=list)  # Files, images, etc.
    agent_name: str | None = None  # Which agent generated this
    task_id: str | None = None  # Associated task ID
    confidence: float | None = None  # Agent confidence score


class ChannelUser(BaseModel):
    """User information from a messaging platform."""

    provider: str
    user_id: str
    display_name: str
    email: str | None = None
    avatar_url: str | None = None
    tenant_id: str | None = None
