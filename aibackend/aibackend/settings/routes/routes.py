"""This module defines the main API router for the application."""
from fastapi import APIRouter

from aibackend.business.routers import business_router
from aibackend.common.routers import health_router
from aibackend.revenue.routers import revenue_router

router = APIRouter(prefix="/api/v1")

router.include_router(health_router)
router.include_router(revenue_router)
router.include_router(business_router)
