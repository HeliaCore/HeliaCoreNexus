"""HeliaCoreNexus CLI.

Usage:
    heliacore serve              # Start platform (auto-detect mode from config)
    heliacore serve --mode full  # Start with real Nexus backend
    heliacore serve --mode demo  # Start with mock backend (no external deps)
    heliacore demo               # Shortcut for: serve --mode demo
"""

from __future__ import annotations

import click
import uvicorn


@click.group()
@click.version_option(package_name="heliacore-nexus-core")
def main():
    """HeliaCoreNexus — Enterprise AI Digital Workforce Platform."""


@main.command()
@click.option("--host", default="0.0.0.0", help="Bind host")
@click.option("--port", default=8080, type=int, help="Bind port")
@click.option("--mode", type=click.Choice(["full", "demo"]), default=None, help="Platform mode")
@click.option("--reload", is_flag=True, help="Enable auto-reload (dev)")
def serve(host: str, port: int, mode: str | None, reload: bool):
    """Start HeliaCoreNexus platform."""
    import os

    if mode:
        os.environ["HELIACORE_MODE"] = mode

    from heliacore.shared.config import HeliaCoreConfig

    config = HeliaCoreConfig()
    if mode:
        config.mode = mode
    config.host = host
    config.port = port

    click.echo(f"Starting HeliaCoreNexus v{config.__class__.__name__} (mode={config.mode})")
    click.echo(f"  -> http://{host}:{port}")
    click.echo(f"  -> Dashboard: http://{host}:{port}/app/")
    click.echo(f"  -> API Docs: http://{host}:{port}/docs")

    uvicorn.run(
        "heliacore.shared.server:create_app",
        host=host,
        port=port,
        reload=reload,
        factory=True,
        log_level=config.log_level,
    )


@main.command()
@click.option("--host", default="0.0.0.0", help="Bind host")
@click.option("--port", default=8080, type=int, help="Bind port")
def demo(host: str, port: int):
    """Start HeliaCoreNexus in demo mode (no external dependencies)."""
    import os

    os.environ["HELIACORE_MODE"] = "demo"

    from heliacore.shared.config import HeliaCoreConfig

    config = HeliaCoreConfig()
    config.mode = "demo"
    config.host = host
    config.port = port

    click.echo("Starting HeliaCoreNexus Demo Mode")
    click.echo("  No external dependencies required (NATS, PostgreSQL, LLM)")
    click.echo(f"  -> http://{host}:{port}")
    click.echo(f"  -> Dashboard: http://{host}:{port}/app/")

    uvicorn.run(
        "heliacore.shared.server:create_app",
        host=host,
        port=port,
        factory=True,
        log_level=config.log_level,
    )


if __name__ == "__main__":
    main()
