"""Tortoise database configuration."""
from typing import Dict, List

from business.models import (
    BusinessAddress,
    BusinessCategory,
    BusinessDetails,
    BusinessFinanceLog,
    BusinessSubCategory,
)
from user.models import User, UserAddress

DATABASE_URL: str = "postgres://postgres:root@localhost:5432/nextgen"


def get_user_models() -> List:
    """Get all models."""
    app_models = [
        User,
        UserAddress,
    ]
    models_list = list({model.__module__ for model in app_models})
    models_list.append("aerich.models")
    return models_list


def get_business_models() -> List:
    """Get all models."""
    app_models = [
        BusinessCategory,
        BusinessSubCategory,
        BusinessDetails,
        BusinessAddress,
        BusinessFinanceLog,
    ]
    models_list = list({model.__module__ for model in app_models})
    models_list.append("aerich.models")
    return models_list


TORTOISE_ORM: Dict = {
    "connections": {
        "default": DATABASE_URL,
    },
    "apps": {
        "user": {  # ← This is the app name
            "models": get_user_models(),  # user models
            "default_connection": "default",
        },
        "business": {  # ← This is the app name
            "models": get_business_models(),
            "default_connection": "default",
        },
    },
}
