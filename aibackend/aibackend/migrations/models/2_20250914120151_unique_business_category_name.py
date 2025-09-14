"""Migration script to upgrade the database schema from version 1 to 2."""
from tortoise import BaseDBAsyncClient


async def upgrade(db: BaseDBAsyncClient) -> str:
    """
    Upgrade the database schema from version 1 to 2.

    This function creates a unique index on the business_business_category table
    to ensure that each business category name is unique.

    :param db: The database client
    :type db: BaseDBAsyncClient
    :return: The SQL statements to upgrade the database schema
    :rtype: str
    """
    return """
        CREATE UNIQUE INDEX IF NOT EXISTS "uid_business_bu_categor_f011bc" ON "business_business_category" ("category_name");"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    """
    Revert the changes made by the upgrade script.

    This function drops the unique index on the business_business_category table
    to remove the uniqueness constraint on the business category name.

    :param db: The database client
    :type db: BaseDBAsyncClient
    :return: The SQL statements to revert the changes
    :rtype: str
    """
    return """
        DROP INDEX IF EXISTS "uid_business_bu_categor_f011bc";"""
