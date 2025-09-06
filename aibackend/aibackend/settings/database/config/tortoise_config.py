"""Tortoise database configuration."""
from typing import Dict

from common.utils import ModelModuleResolver

DATABASE_URL: str = "postgres://postgres:root@localhost:5432/nextgen"

USER_MODELS = ModelModuleResolver.modules_for_app("user")
BUSINESS_MODELS = ModelModuleResolver.modules_for_app("business")

TORTOISE_ORM: Dict = {
    "connections": {
        "default": DATABASE_URL,
    },
    "apps": {
        "user": {
            "models": USER_MODELS,
            "default_connection": "default",
        },
        "business": {
            "models": BUSINESS_MODELS,
            "default_connection": "default",
        },
    },
}
