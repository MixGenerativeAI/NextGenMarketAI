"""This module initializes the NextGenAI application."""
from fastapi import FastAPI

from aibackend.common.routers.base_api_router import base_api_router

app = FastAPI()

app.include_router(base_api_router)
