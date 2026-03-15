"""Unified HeliaCoreNexus server assembly.

Creates a single FastAPI application that mounts:
- Nexus A2A platform routes at /v1/ (full mode)
- AgentVerse backend routes at /api/v1/
- AgentVerse WebSocket at /ws
- Channel adapter routes at /v1/channels/
- Demo sandbox routes at /v1/demo/
- Static frontend at / (SPA fallback)
"""

from __future__ import annotations

import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from heliacore.shared.config import HeliaCoreConfig
from heliacore.shared.version import VERSION

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Composed lifespan manager for all subsystems."""
    config: HeliaCoreConfig = app.state.config

    logger.info("HeliaCoreNexus %s starting (mode=%s)", VERSION, config.mode)

    if config.mode == "full":
        # Start real Nexus subsystems
        # (Registry, Gateway, Orchestrator, Consensus, LLM Gateway, etc.)
        logger.info("Starting Nexus platform subsystems...")
        # TODO: Import and initialize nexus.server.create_app() routers

    if config.mode == "demo":
        # Start mock Nexus
        logger.info("Starting mock Nexus for demo mode...")
        # TODO: Import and initialize heliacore_demo.mock_nexus

    logger.info("HeliaCoreNexus %s ready at http://%s:%d", VERSION, config.host, config.port)

    yield

    logger.info("HeliaCoreNexus shutting down...")


def create_app(config: HeliaCoreConfig | None = None) -> FastAPI:
    """Create the unified HeliaCoreNexus FastAPI application."""
    if config is None:
        config = HeliaCoreConfig()

    app = FastAPI(
        title="HeliaCoreNexus",
        description="Enterprise AI Digital Workforce Platform",
        version=VERSION,
        lifespan=lifespan,
        docs_url="/docs",
        redoc_url="/redoc",
    )
    app.state.config = config

    # --- CORS ---
    app.add_middleware(
        CORSMiddleware,
        allow_origins=config.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # --- Health Check (no auth) ---
    @app.get("/health", tags=["System"])
    async def health():
        return {
            "status": "healthy",
            "version": VERSION,
            "mode": config.mode,
        }

    @app.get("/v1/version", tags=["System"])
    async def version():
        return {"version": VERSION, "mode": config.mode}

    # --- Mount Nexus routes (full mode) ---
    if config.mode == "full":
        _mount_nexus_routes(app, config)

    # --- Mount Demo routes (demo mode) ---
    if config.mode == "demo":
        _mount_demo_routes(app, config)

    # --- Mount Channel routes ---
    if config.channels_enabled:
        _mount_channel_routes(app, config)

    # --- Mount Frontend Static Files ---
    if config.frontend_enabled:
        _mount_frontend(app, config)

    return app


def _mount_nexus_routes(app: FastAPI, config: HeliaCoreConfig):
    """Mount real Nexus platform routes."""
    logger.info("Mounting Nexus A2A platform routes at /v1/")
    # TODO: Import nexus routers and mount them
    # from heliacore.nexus.registry.api import router as registry_router
    # from heliacore.nexus.gateway.api import router as gateway_router
    # from heliacore.nexus.orchestration.api import router as orchestrator_router
    # from heliacore.nexus.consensus.api import router as consensus_router
    # app.include_router(registry_router, prefix="/v1")
    # app.include_router(gateway_router, prefix="/v1")
    # app.include_router(orchestrator_router, prefix="/v1")
    # app.include_router(consensus_router, prefix="/v1")


def _mount_demo_routes(app: FastAPI, config: HeliaCoreConfig):
    """Mount demo sandbox routes."""
    logger.info("Mounting demo sandbox routes at /v1/demo/")
    # TODO: Import and mount demo routes
    # from heliacore_demo.api import router as demo_router
    # app.include_router(demo_router, prefix="/v1/demo")


def _mount_channel_routes(app: FastAPI, config: HeliaCoreConfig):
    """Mount channel adapter webhook routes."""
    logger.info("Mounting channel adapter routes at /v1/channels/")
    # TODO: Import and mount channel routes
    # from heliacore_channels.router import router as channel_router
    # app.include_router(channel_router, prefix="/v1/channels")


def _mount_frontend(app: FastAPI, config: HeliaCoreConfig):
    """Mount AgentVerse frontend as static files with SPA fallback."""
    frontend_dir = config.frontend_dir
    if not frontend_dir:
        # Auto-detect from package
        pkg_dir = Path(__file__).parent.parent / "static" / "agentverse"
        if pkg_dir.exists():
            frontend_dir = str(pkg_dir)

    if frontend_dir and Path(frontend_dir).exists():
        logger.info("Serving frontend from %s", frontend_dir)
        app.mount("/app", StaticFiles(directory=frontend_dir, html=True), name="frontend")
    else:
        logger.warning("Frontend directory not found, skipping static file serving")
