"""HeliaCoreNexus Channel Adapters.

Enterprise messaging integrations for Microsoft Teams, Slack, LINE, and Google Workspace.
"""

from heliacore_channels.base import AbstractChannelAdapter
from heliacore_channels.models import (
    Attachment,
    ChannelMessage,
    ChannelResponse,
    ChannelUser,
)

__all__ = [
    "AbstractChannelAdapter",
    "Attachment",
    "ChannelMessage",
    "ChannelResponse",
    "ChannelUser",
]
