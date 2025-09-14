"""Tortoise ORM configuration for the AI backend database."""
from aibackend.settings.database import DatabaseInitializer

db_initializer = DatabaseInitializer(
    db_url="postgres://postgres:root@localhost:5432/nextgen"
)
TORTOISE_ORM = db_initializer.generate_tortoise_orm_dict()
