"""FastAPI router that dispatches incoming webhooks to channel adapters.

Mount this router into any FastAPI application::

    from heliacore_channels.router import create_channel_router

    app = FastAPI()
    app.include_router(create_channel_router(registry))
"""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, Callable, Awaitable

from fastapi import APIRouter, Request, Response

if TYPE_CHECKING:
    from heliacore_channels.registry import ChannelRegistry

logger = logging.getLogger(__name__)

# Type alias for the optional message handler callback.
MessageHandler = Callable[["ChannelMessage"], Awaitable["ChannelResponse | None"]]


def create_channel_router(
    registry: "ChannelRegistry",
    *,
    message_handler: MessageHandler | None = None,
    prefix: str = "/v1/channels",
) -> APIRouter:
    """Build an :class:`~fastapi.APIRouter` wired to *registry*.

    Parameters
    ----------
    registry:
        The :class:`ChannelRegistry` containing registered adapters.
    message_handler:
        Optional async callback invoked with every parsed
        :class:`ChannelMessage`.  If it returns a
        :class:`ChannelResponse`, the response is sent back through the
        adapter.  When ``None``, the router simply acknowledges the webhook.
    prefix:
        URL prefix for all channel endpoints.
    """
    router = APIRouter(prefix=prefix, tags=["channels"])

    @router.post("/{provider}/webhook")
    async def channel_webhook(provider: str, request: Request) -> Response:
        """Receive a webhook from *provider* and process it."""
        adapter = registry.get(provider)
        if adapter is None:
            return Response(
                status_code=404,
                content=f"No adapter registered for provider '{provider}'.",
            )

        # Step 1 — verify request authenticity.
        try:
            is_valid = await adapter.verify_request(request)
        except Exception:
            logger.exception("Error verifying request for provider '%s'.", provider)
            return Response(status_code=500, content="Internal verification error.")

        if not is_valid:
            return Response(status_code=401, content="Unauthorized")

        # Step 2 — parse the inbound message.
        try:
            message = await adapter.parse_message(request)
        except Exception:
            logger.exception("Error parsing message for provider '%s'.", provider)
            return Response(status_code=400, content="Bad request.")

        # Step 3 — hand off to the message handler (e.g., Nexus Gateway).
        if message_handler is not None:
            try:
                channel_response = await message_handler(message)
            except Exception:
                logger.exception("Message handler raised an error.")
                channel_response = None

            # Step 4 — send response back through the channel.
            if channel_response is not None:
                try:
                    await adapter.send_response(message.channel_id, channel_response)
                except Exception:
                    logger.exception(
                        "Error sending response on provider '%s'.", provider
                    )

        return Response(status_code=200, content="OK")

    @router.get("/{provider}/health")
    async def channel_health(provider: str) -> dict:
        """Simple health check for a provider adapter."""
        if provider not in registry:
            return {"provider": provider, "status": "not_registered"}
        return {"provider": provider, "status": "ok"}

    @router.get("/")
    async def list_providers() -> dict:
        """List all registered channel providers."""
        return {"providers": registry.providers}

    return router
