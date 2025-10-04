"""This module contains database migrations."""
from tortoise import BaseDBAsyncClient


async def upgrade(db: BaseDBAsyncClient) -> str:
    """
    Upgrade the database schema from version 1 to 2.

    This script adds a field 'expense_category_type_id' to the 'business_business_finance_log' table
    and a foreign key constraint to the 'common_sub_category' table.

    :param db: The database client
    :type db: BaseDBAsyncClient
    :return: The SQL queries to be executed to upgrade the database schema
    :rtype: str
    """
    return """
        ALTER TABLE "business_business_finance_log" ADD "expense_category_type_id" UUID;
        ALTER TABLE "business_business_finance_log" ADD CONSTRAINT
        "fk_business_common_s_28caf71e" FOREIGN KEY ("expense_category_type_id")
        REFERENCES "common_sub_category" ("id") ON DELETE CASCADE;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    """
    Revert the changes made by the upgrade script.

    Args:
    db (BaseDBAsyncClient): The database client.

    Returns:
    str: The SQL queries to be executed to revert the changes.
    """
    return """
        ALTER TABLE "business_business_finance_log" DROP CONSTRAINT IF EXISTS "fk_business_common_s_28caf71e";
        ALTER TABLE "business_business_finance_log" DROP COLUMN "expense_category_type_id";"""
