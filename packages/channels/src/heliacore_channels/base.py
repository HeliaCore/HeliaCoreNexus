"""Abstract base class for enterprise messaging channel adapters."""

from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime

from fastapi import Request, Response

from heliacore_channels.models import ChannelMessage, ChannelResponse


class AbstractChannelAdapter(ABC):
    """Base class for enterprise messaging channel adapters.

    Each adapter handles:
    1. Webhook verification (platform-specific signature/token validation)
    2. Inbound message parsing (platform format -> ChannelMessage)
    3. Outbound response formatting (agent result -> platform-native rich message)
    4. Message delivery (send back to the channel)

    Subclasses must implement all abstract methods.
    """

    provider: str  # "teams" | "slack" | "line" | "google" | "mock"

    @abstractmethod
    async def verify_request(self, request: Request) -> bool:
        """Verify the authenticity of an incoming webhook request.

        Each platform uses different verification:
        - Slack: HMAC-SHA256 signature header
        - LINE: X-Line-Signature header
        - Teams: Azure AD JWT token
        - Google: Bearer token from Google service account
        """

    @abstractmethod
    async def parse_message(self, request: Request) -> ChannelMessage:
        """Parse platform-specific webhook payload into unified ChannelMessage."""

    @abstractmethod
    async def send_response(
        self, channel_id: str, response: ChannelResponse
    ) -> bool:
        """Send a response back to the messaging channel."""

    @abstractmethod
    def format_rich_message(
        self, text: str, artifacts: list[dict] | None = None
    ) -> dict:
        """Format response as platform-native rich message.

        Returns platform-specific payload:
        - Teams: Adaptive Card JSON
        - Slack: Block Kit blocks
        - LINE: Flex Message
        - Google: Card v2
        """

    async def handle_webhook(self, request: Request) -> Response:
        """Full webhook handling pipeline.

        1. Verify request authenticity
        2. Parse message
        3. Route to agent (via Nexus Gateway or MockNexus)
        4. Format and send response

        Override this method for platform-specific webhook behavior
        (e.g., Slack URL verification challenge).
        """
        if not await self.verify_request(request):
            return Response(status_code=401, content="Unauthorized")

        message = await self.parse_message(request)
        # Route to Nexus — implemented by the router, not the adapter
        return Response(status_code=200, content="OK")
