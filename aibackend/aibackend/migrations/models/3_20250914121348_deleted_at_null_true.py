"""Migration script to upgrade the database schema from version 2 to 3."""
from tortoise import BaseDBAsyncClient


async def upgrade(db: BaseDBAsyncClient) -> str:
    """
    Upgrade the database schema from version 2 to 3.

    This function updates the deleted_at column of the administrator_app_user, user_user, user_user_address,
    user_user_finance_log, business_business_address, business_business_category, business_business_details,
    business_business_finance_log, and business_business_sub_category tables to have a NOT NULL constraint.

    :param db: The database client
    :type db: BaseDBAsyncClient
    :return: The SQL statements to upgrade the database schema
    :rtype: str
    """
    return """
        ALTER TABLE "administrator_app_user" ALTER COLUMN "deleted_at" DROP NOT NULL;
        ALTER TABLE "administrator_app_user" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "user_user" ALTER COLUMN "deleted_at" DROP NOT NULL;
        ALTER TABLE "user_user" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "user_user_address" ALTER COLUMN "deleted_at" DROP NOT NULL;
        ALTER TABLE "user_user_address" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "user_user_finance_log" ALTER COLUMN "deleted_at" DROP NOT NULL;
        ALTER TABLE "user_user_finance_log" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "business_business_address" ALTER COLUMN "deleted_at" DROP NOT NULL;
        ALTER TABLE "business_business_address" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "business_business_category" ALTER COLUMN "deleted_at" DROP NOT NULL;
        ALTER TABLE "business_business_category" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "business_business_details" ALTER COLUMN "deleted_at" DROP NOT NULL;
        ALTER TABLE "business_business_details" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "business_business_finance_log" ALTER COLUMN "deleted_at" DROP NOT NULL;
        ALTER TABLE "business_business_finance_log" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "business_business_sub_category" ALTER COLUMN "deleted_at" DROP NOT NULL;
        ALTER TABLE "business_business_sub_category" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    """
    Revert the changes made by the upgrade script.

    This function sets the deleted_at column of various tables to be NOT NULL
    and changes the type to TIMESTAMPTZ.

    :param db: The database client
    :type db: BaseDBAsyncClient
    :return: The SQL statements to revert the changes
    :rtype: str
    """
    return """
        ALTER TABLE "user_user" ALTER COLUMN "deleted_at" SET NOT NULL;
        ALTER TABLE "user_user" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "administrator_app_user" ALTER COLUMN "deleted_at" SET NOT NULL;
        ALTER TABLE "administrator_app_user" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "user_user_address" ALTER COLUMN "deleted_at" SET NOT NULL;
        ALTER TABLE "user_user_address" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "user_user_finance_log" ALTER COLUMN "deleted_at" SET NOT NULL;
        ALTER TABLE "user_user_finance_log" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "business_business_address" ALTER COLUMN "deleted_at" SET NOT NULL;
        ALTER TABLE "business_business_address" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "business_business_details" ALTER COLUMN "deleted_at" SET NOT NULL;
        ALTER TABLE "business_business_details" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "business_business_category" ALTER COLUMN "deleted_at" SET NOT NULL;
        ALTER TABLE "business_business_category" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "business_business_finance_log" ALTER COLUMN "deleted_at" SET NOT NULL;
        ALTER TABLE "business_business_finance_log" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "business_business_sub_category" ALTER COLUMN "deleted_at" SET NOT NULL;
        ALTER TABLE "business_business_sub_category" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;"""
