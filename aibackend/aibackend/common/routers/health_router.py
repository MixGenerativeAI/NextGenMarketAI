"""This module contains the router for the health endpoint."""
from fastapi import APIRouter

from ..views.health import HealthView

health_view = HealthView()

health_router = APIRouter(prefix="/health", tags=["Health"])
health_router.add_api_route("", health_view.health, methods=["GET"])
