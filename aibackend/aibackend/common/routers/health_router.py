"""This module contains the router for the health endpoint."""
from fastapi import APIRouter

from aibackend.common.views.health import HealthView

from .base_api_router import base_api_router

health_view = HealthView()

health_router = APIRouter(prefix="/health", tags=["Health"])
health_router.add_api_route("", health_view.health, methods=["GET"])

# Attach this router under base_api_router
base_api_router.include_router(health_router)
