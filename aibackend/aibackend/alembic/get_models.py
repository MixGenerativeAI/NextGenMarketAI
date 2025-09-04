"""
Import models required for Alembic migrations.

This function ensures that necessary models are imported to guarantee proper behavior of Alembic during
database migrations. It specifically imports the `BaseModel` class and returns it, allowing Alembic to
recognize the database schema.

:return: The BaseModel class needed for Alembic migrations.
:rtype: BaseModel
"""
from typing import TYPE_CHECKING

from aibackend.administrator.models import AppUser

if TYPE_CHECKING:
    from sqlmodel import SQLModel


def import_models_for_alembic() -> "SQLModel":
    """
    Import models for Alembic migrations.

    This function ensures that the base model class is imported, which is essential for Alembic to
    discover the models and generate migration scripts properly.

    :return: The base SQLModel class for Alembic to use for migrations.
    :rtype: SQLModel
    """
    return AppUser
