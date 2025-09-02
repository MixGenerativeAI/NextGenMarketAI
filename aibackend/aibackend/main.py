"""This module initializes the NextGenAI application."""
from common.routers.base_api_router import base_api_router
from fastapi import FastAPI

app = FastAPI()

app.include_router(base_api_router)
