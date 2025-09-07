from tortoise import BaseDBAsyncClient


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "user_user" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "user_user_address" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "user_user_finance_log" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "user_user" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "user_user_address" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;
        ALTER TABLE "user_user_finance_log" ALTER COLUMN "deleted_at" TYPE TIMESTAMPTZ USING "deleted_at"::TIMESTAMPTZ;"""
