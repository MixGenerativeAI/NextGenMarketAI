"""This module contains the base router for the API."""
from fastapi import APIRouter

base_api_router = APIRouter(prefix="/api/v1")
