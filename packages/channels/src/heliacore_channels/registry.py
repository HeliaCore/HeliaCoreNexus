"""Channel adapter discovery and registration.

The registry keeps a mapping of provider name to adapter instance and
supports both explicit registration and automatic discovery of adapters
whose optional dependencies are installed.
"""

from __future__ import annotations

import importlib
import logging
from typing import Iterator

from heliacore_channels.base import AbstractChannelAdapter

logger = logging.getLogger(__name__)

# Mapping from provider name to its module path and class name.
_BUILTIN_ADAPTERS: dict[str, tuple[str, str]] = {
    "mock": ("heliacore_channels.mock.adapter", "MockChannelAdapter"),
    "teams": ("heliacore_channels.teams.adapter", "TeamsChannelAdapter"),
    "slack": ("heliacore_channels.slack.adapter", "SlackChannelAdapter"),
    "line": ("heliacore_channels.line.adapter", "LineChannelAdapter"),
    "google": ("heliacore_channels.google.adapter", "GoogleChatChannelAdapter"),
}


class ChannelRegistry:
    """Central registry for channel adapter instances.

    Usage::

        registry = ChannelRegistry()
        registry.register("mock", MockChannelAdapter())

        adapter = registry.get("mock")
    """

    def __init__(self) -> None:
        self._adapters: dict[str, AbstractChannelAdapter] = {}

    # -- Registration -------------------------------------------------------

    def register(self, provider: str, adapter: AbstractChannelAdapter) -> None:
        """Register an adapter instance under the given provider name."""
        if not isinstance(adapter, AbstractChannelAdapter):
            raise TypeError(
                f"Expected an AbstractChannelAdapter instance, got {type(adapter).__name__}"
            )
        self._adapters[provider] = adapter
        logger.info("Registered channel adapter: %s", provider)

    def unregister(self, provider: str) -> None:
        """Remove a previously registered adapter."""
        self._adapters.pop(provider, None)

    # -- Lookup -------------------------------------------------------------

    def get(self, provider: str) -> AbstractChannelAdapter | None:
        """Return the adapter for *provider*, or ``None`` if not registered."""
        return self._adapters.get(provider)

    def __getitem__(self, provider: str) -> AbstractChannelAdapter:
        try:
            return self._adapters[provider]
        except KeyError:
            raise KeyError(
                f"No channel adapter registered for provider '{provider}'. "
                f"Registered providers: {', '.join(self._adapters) or '(none)'}"
            ) from None

    def __contains__(self, provider: str) -> bool:
        return provider in self._adapters

    def __iter__(self) -> Iterator[str]:
        return iter(self._adapters)

    def __len__(self) -> int:
        return len(self._adapters)

    @property
    def providers(self) -> list[str]:
        """List all registered provider names."""
        return list(self._adapters)

    # -- Auto-discovery -----------------------------------------------------

    def auto_discover(self) -> list[str]:
        """Try to import and register every built-in adapter.

        Adapters whose optional SDK dependencies are missing are silently
        skipped.  Returns the list of provider names that were successfully
        registered.
        """
        registered: list[str] = []
        for provider, (module_path, class_name) in _BUILTIN_ADAPTERS.items():
            if provider in self._adapters:
                registered.append(provider)
                continue
            try:
                module = importlib.import_module(module_path)
                adapter_cls = getattr(module, class_name)
                self.register(provider, adapter_cls())
                registered.append(provider)
            except ImportError:
                logger.debug(
                    "Skipping '%s' adapter — optional dependency not installed.",
                    provider,
                )
            except Exception:
                logger.warning(
                    "Failed to auto-register '%s' adapter.", provider, exc_info=True
                )
        return registered


# Module-level default registry for convenience.
default_registry = ChannelRegistry()
