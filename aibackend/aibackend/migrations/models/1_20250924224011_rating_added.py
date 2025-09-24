"""This module contains database migrations."""
from tortoise import BaseDBAsyncClient


async def upgrade(db: BaseDBAsyncClient) -> str:
    """Upgrade the database."""
    return """
        ALTER TABLE "business_business_details" ADD "rating" DOUBLE PRECISION;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    """Downgrade from 1.2025092422411 rating to 1.2."""
    return """
        ALTER TABLE "business_business_details" DROP COLUMN "rating";"""
