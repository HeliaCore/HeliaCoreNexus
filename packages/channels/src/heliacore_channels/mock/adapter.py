"""Mock channel adapter for demo and testing.

Requires no external SDKs.  Messages are stored in-memory so that tests
and demo scripts can inspect what was sent and received without any
network I/O.
"""

from __future__ import annotations

import logging
import uuid
from collections import defaultdict
from datetime import datetime, timezone
from typing import Any

from fastapi import Request, Response

from heliacore_channels.base import AbstractChannelAdapter
from heliacore_channels.models import ChannelMessage, ChannelResponse

logger = logging.getLogger(__name__)


class MockChannelAdapter(AbstractChannelAdapter):
    """In-memory adapter for development, tests, and demo mode.

    Every received message and every outbound response is stored in
    :attr:`inbox` and :attr:`outbox` respectively so they can be
    inspected programmatically.
    """

    provider: str = "mock"

    def __init__(self) -> None:
        # inbox:  list of ChannelMessage objects parsed from requests
        self.inbox: list[ChannelMessage] = []
        # outbox: channel_id -> list of ChannelResponse objects sent
        self.outbox: dict[str, list[ChannelResponse]] = defaultdict(list)

    # -- AbstractChannelAdapter implementation ------------------------------

    async def verify_request(self, request: Request) -> bool:
        """Accept all requests — no signature verification in mock mode.

        An optional ``X-Mock-Reject`` header can be set to ``"true"`` to
        simulate a verification failure (useful in tests).
        """
        reject = request.headers.get("X-Mock-Reject", "").lower()
        return reject != "true"

    async def parse_message(self, request: Request) -> ChannelMessage:
        """Parse a JSON body into a :class:`ChannelMessage`.

        Expected JSON payload::

            {
                "channel_id": "demo-channel",
                "user_id": "user-1",
                "user_name": "Alice",
                "text": "Hello, agent!"
            }

        All other fields are optional and forwarded as ``metadata``.
        """
        body: dict[str, Any] = await request.json()

        message = ChannelMessage(
            provider=self.provider,
            channel_id=body.get("channel_id", "mock-channel"),
            user_id=body.get("user_id", "mock-user"),
            user_name=body.get("user_name", "Mock User"),
            text=body.get("text", ""),
            tenant_id=body.get("tenant_id"),
            reply_to=body.get("reply_to"),
            timestamp=datetime.now(tz=timezone.utc),
            metadata={
                k: v
                for k, v in body.items()
                if k
                not in {
                    "channel_id",
                    "user_id",
                    "user_name",
                    "text",
                    "tenant_id",
                    "reply_to",
                }
            },
        )
        self.inbox.append(message)
        logger.debug("Mock adapter received message: %s", message.text[:80])
        return message

    async def send_response(
        self, channel_id: str, response: ChannelResponse
    ) -> bool:
        """Store the response in-memory and return ``True``."""
        self.outbox[channel_id].append(response)
        logger.debug(
            "Mock adapter sent response to '%s': %s",
            channel_id,
            response.text[:80],
        )
        return True

    def format_rich_message(
        self, text: str, artifacts: list[dict] | None = None
    ) -> dict:
        """Return a simple dict — no platform-specific formatting needed."""
        msg: dict[str, Any] = {
            "id": uuid.uuid4().hex[:12],
            "text": text,
        }
        if artifacts:
            msg["artifacts"] = artifacts
        return msg

    async def handle_webhook(self, request: Request) -> Response:
        """Process webhook and return the mock response as JSON for easy testing."""
        if not await self.verify_request(request):
            return Response(status_code=401, content="Unauthorized")

        message = await self.parse_message(request)
        return Response(
            status_code=200,
            media_type="application/json",
            content=message.model_dump_json(),
        )

    # -- Convenience helpers for testing ------------------------------------

    def clear(self) -> None:
        """Clear all stored messages and responses."""
        self.inbox.clear()
        self.outbox.clear()

    def last_message(self) -> ChannelMessage | None:
        """Return the most recently received message, or ``None``."""
        return self.inbox[-1] if self.inbox else None

    def responses_for(self, channel_id: str) -> list[ChannelResponse]:
        """Return all responses sent to *channel_id*."""
        return list(self.outbox.get(channel_id, []))
