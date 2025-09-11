"""Migration script to upgrade the database schema from version 0 to 1."""
from tortoise import BaseDBAsyncClient


async def upgrade(db: BaseDBAsyncClient) -> str:
    """
    Upgrade the database schema from version 0 to 1.

    :param db: The database client
    :type db: BaseDBAsyncClient
    :return: The SQL statements to upgrade the database schema
    :rtype: str
    """
    return """
        CREATE TABLE IF NOT EXISTS "administrator_app_user" (
    "id" UUID NOT NULL PRIMARY KEY,
    "created_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "is_deleted" BOOL NOT NULL DEFAULT False,
    "deleted_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "email" VARCHAR(50) NOT NULL UNIQUE,
    "password" VARCHAR(32) NOT NULL,
    "is_active" BOOL NOT NULL DEFAULT True,
    "is_superuser" BOOL NOT NULL DEFAULT False
);
COMMENT ON COLUMN "administrator_app_user"."id" IS 'Unique ID associated with this instance.';
COMMENT ON COLUMN "administrator_app_user"."created_at" IS 'Timestamp when the record was created.';
COMMENT ON COLUMN "administrator_app_user"."updated_at" IS 'Timestamp when the record was last updated.';
COMMENT ON COLUMN "administrator_app_user"."is_deleted" IS 'Flag representing whether the object is deleted.';
COMMENT ON COLUMN "administrator_app_user"."deleted_at" IS 'Timestamp when the object was deleted.';
COMMENT ON COLUMN "administrator_app_user"."email" IS 'The email address of the user.';
COMMENT ON COLUMN "administrator_app_user"."password" IS 'The password of the user.';
COMMENT ON COLUMN "administrator_app_user"."is_active" IS 'The user is active.';
COMMENT ON COLUMN "administrator_app_user"."is_superuser" IS 'The user is a application superuser.';
COMMENT ON TABLE "administrator_app_user" IS 'Administrator/System User to manage application data.';
CREATE TABLE IF NOT EXISTS "user_user" (
    "id" UUID NOT NULL PRIMARY KEY,
    "created_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "is_deleted" BOOL NOT NULL DEFAULT False,
    "deleted_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "email" VARCHAR(50) NOT NULL UNIQUE,
    "password" VARCHAR(32) NOT NULL,
    "is_active" BOOL NOT NULL DEFAULT True,
    "username" VARCHAR(20) NOT NULL,
    "gender" VARCHAR(6) NOT NULL DEFAULT 'Male',
    "phone" INT NOT NULL,
    "user_type" VARCHAR(8) NOT NULL DEFAULT 'Consumer'
);
COMMENT ON COLUMN "user_user"."id" IS 'Unique ID associated with this instance.';
COMMENT ON COLUMN "user_user"."created_at" IS 'Timestamp when the record was created.';
COMMENT ON COLUMN "user_user"."updated_at" IS 'Timestamp when the record was last updated.';
COMMENT ON COLUMN "user_user"."is_deleted" IS 'Flag representing whether the object is deleted.';
COMMENT ON COLUMN "user_user"."deleted_at" IS 'Timestamp when the object was deleted.';
COMMENT ON COLUMN "user_user"."email" IS 'The email address of the user.';
COMMENT ON COLUMN "user_user"."password" IS 'The password of the user.';
COMMENT ON COLUMN "user_user"."is_active" IS 'The user is active.';
COMMENT ON COLUMN "user_user"."username" IS 'Username of user.';
COMMENT ON COLUMN "user_user"."gender" IS 'The gender of the user';
COMMENT ON COLUMN "user_user"."phone" IS 'The phone number of the user.';
COMMENT ON COLUMN "user_user"."user_type" IS 'The type of the user.';
COMMENT ON TABLE "user_user" IS 'User model';
CREATE TABLE IF NOT EXISTS "user_user_address" (
    "id" UUID NOT NULL PRIMARY KEY,
    "is_deleted" BOOL NOT NULL DEFAULT False,
    "deleted_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "created_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "city" VARCHAR(20) NOT NULL,
    "state" VARCHAR(32) NOT NULL,
    "country" VARCHAR(20) NOT NULL,
    "street_address" TEXT NOT NULL,
    "address_type" VARCHAR(4) NOT NULL DEFAULT 'Home',
    "user_id_id" UUID NOT NULL REFERENCES "user_user" ("id") ON DELETE CASCADE
);
COMMENT ON COLUMN "user_user_address"."id" IS 'Unique ID associated with this instance.';
COMMENT ON COLUMN "user_user_address"."is_deleted" IS 'Flag representing whether the object is deleted.';
COMMENT ON COLUMN "user_user_address"."deleted_at" IS 'Timestamp when the object was deleted.';
COMMENT ON COLUMN "user_user_address"."created_at" IS 'Timestamp when the record was created.';
COMMENT ON COLUMN "user_user_address"."updated_at" IS 'Timestamp when the record was last updated.';
COMMENT ON COLUMN "user_user_address"."city" IS 'city';
COMMENT ON COLUMN "user_user_address"."state" IS 'state';
COMMENT ON COLUMN "user_user_address"."country" IS 'country';
COMMENT ON COLUMN "user_user_address"."street_address" IS 'street address';
COMMENT ON COLUMN "user_user_address"."address_type" IS 'Address of the user.';
COMMENT ON COLUMN "user_user_address"."user_id_id" IS 'User ID associated with this address.';
COMMENT ON TABLE "user_user_address" IS 'Address associated with a user.';
CREATE TABLE IF NOT EXISTS "user_user_finance_log" (
    "id" UUID NOT NULL PRIMARY KEY,
    "is_deleted" BOOL NOT NULL DEFAULT False,
    "deleted_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "created_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "duration_type" VARCHAR(7) NOT NULL DEFAULT 'Month',
    "transaction_type" VARCHAR(7) NOT NULL DEFAULT 'INCOME',
    "amount" DECIMAL(5,5) NOT NULL,
    "user_id_id" UUID NOT NULL REFERENCES "user_user" ("id") ON DELETE CASCADE
);
COMMENT ON COLUMN "user_user_finance_log"."id" IS 'Unique ID associated with this instance.';
COMMENT ON COLUMN "user_user_finance_log"."is_deleted" IS 'Flag representing whether the object is deleted.';
COMMENT ON COLUMN "user_user_finance_log"."deleted_at" IS 'Timestamp when the object was deleted.';
COMMENT ON COLUMN "user_user_finance_log"."created_at" IS 'Timestamp when the record was created.';
COMMENT ON COLUMN "user_user_finance_log"."updated_at" IS 'Timestamp when the record was last updated.';
COMMENT ON COLUMN "user_user_finance_log"."duration_type" IS 'Duration of transaction duration.';
COMMENT ON COLUMN "user_user_finance_log"."transaction_type" IS 'Transaction type of person/business.';
COMMENT ON COLUMN "user_user_finance_log"."amount" IS 'Amount of money paid/spend in the transaction.';
COMMENT ON COLUMN "user_user_finance_log"."user_id_id" IS 'User ID associated with this finance log.';
COMMENT ON TABLE "user_user_finance_log" IS 'User Finance Log of individual user.';
CREATE TABLE IF NOT EXISTS "business_business_category" (
    "id" UUID NOT NULL PRIMARY KEY,
    "is_deleted" BOOL NOT NULL DEFAULT False,
    "deleted_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "created_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "category_name" VARCHAR(20) NOT NULL,
    "description" TEXT NOT NULL
);
COMMENT ON COLUMN "business_business_category"."id" IS 'Unique ID associated with this instance.';
COMMENT ON COLUMN "business_business_category"."is_deleted" IS 'Flag representing whether the object is deleted.';
COMMENT ON COLUMN "business_business_category"."deleted_at" IS 'Timestamp when the object was deleted.';
COMMENT ON COLUMN "business_business_category"."created_at" IS 'Timestamp when the record was created.';
COMMENT ON COLUMN "business_business_category"."updated_at" IS 'Timestamp when the record was last updated.';
COMMENT ON COLUMN "business_business_category"."category_name" IS 'Business category name.';
COMMENT ON COLUMN "business_business_category"."description" IS 'Business category description.';
COMMENT ON TABLE "business_business_category" IS 'Business category for the business/business details.';
CREATE TABLE IF NOT EXISTS "business_business_sub_category" (
    "id" UUID NOT NULL PRIMARY KEY,
    "is_deleted" BOOL NOT NULL DEFAULT False,
    "deleted_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "created_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "category_name" VARCHAR(20) NOT NULL,
    "description" TEXT NOT NULL,
    "business_category_id" UUID NOT NULL REFERENCES "business_business_category" ("id") ON DELETE CASCADE
);
COMMENT ON COLUMN "business_business_sub_category"."id" IS 'Unique ID associated with this instance.';
COMMENT ON COLUMN "business_business_sub_category"."is_deleted" IS 'Flag representing whether the object is deleted.';
COMMENT ON COLUMN "business_business_sub_category"."deleted_at" IS 'Timestamp when the object was deleted.';
COMMENT ON COLUMN "business_business_sub_category"."created_at" IS 'Timestamp when the record was created.';
COMMENT ON COLUMN "business_business_sub_category"."updated_at" IS 'Timestamp when the record was last updated.';
COMMENT ON COLUMN "business_business_sub_category"."category_name" IS 'Business sub-category name.';
COMMENT ON COLUMN "business_business_sub_category"."description" IS 'Business sub-category description.';
COMMENT ON COLUMN "business_business_sub_category"."business_category_id" IS 'Business sub-category ID.';
COMMENT ON TABLE "business_business_sub_category" IS 'Business sub-category for the business/business details.';
CREATE TABLE IF NOT EXISTS "business_business_details" (
    "id" UUID NOT NULL PRIMARY KEY,
    "is_deleted" BOOL NOT NULL DEFAULT False,
    "deleted_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "created_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "business_name" VARCHAR(50) NOT NULL,
    "business_url" VARCHAR(75) NOT NULL,
    "business_category_id" UUID NOT NULL REFERENCES "business_business_category" ("id") ON DELETE CASCADE,
    "business_sub_category_id" UUID NOT NULL REFERENCES "business_business_sub_category" ("id") ON DELETE CASCADE,
    "user_id" UUID NOT NULL REFERENCES "user_user" ("id") ON DELETE CASCADE
);
COMMENT ON COLUMN "business_business_details"."id" IS 'Unique ID associated with this instance.';
COMMENT ON COLUMN "business_business_details"."is_deleted" IS 'Flag representing whether the object is deleted.';
COMMENT ON COLUMN "business_business_details"."deleted_at" IS 'Timestamp when the object was deleted.';
COMMENT ON COLUMN "business_business_details"."created_at" IS 'Timestamp when the record was created.';
COMMENT ON COLUMN "business_business_details"."updated_at" IS 'Timestamp when the record was last updated.';
COMMENT ON COLUMN "business_business_details"."business_name" IS 'Business name.';
COMMENT ON COLUMN "business_business_details"."business_url" IS 'Business website URL.';
COMMENT ON COLUMN "business_business_details"."business_category_id" IS 'Business category associated with this business.';
COMMENT ON COLUMN "business_business_details"."business_sub_category_id" IS 'Business associated with this subcategory.';
COMMENT ON COLUMN "business_business_details"."user_id" IS 'User ID who owns this business.';
COMMENT ON TABLE "business_business_details" IS 'Business details associated with a user if user type is Business.';
CREATE TABLE IF NOT EXISTS "business_business_address" (
    "id" UUID NOT NULL PRIMARY KEY,
    "is_deleted" BOOL NOT NULL DEFAULT False,
    "deleted_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "created_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "city" VARCHAR(20) NOT NULL,
    "state" VARCHAR(32) NOT NULL,
    "country" VARCHAR(20) NOT NULL,
    "street_address" TEXT NOT NULL,
    "address_type" VARCHAR(4) NOT NULL DEFAULT 'Home',
    "business_details_id" UUID NOT NULL REFERENCES "business_business_details" ("id") ON DELETE CASCADE
);
COMMENT ON COLUMN "business_business_address"."id" IS 'Unique ID associated with this instance.';
COMMENT ON COLUMN "business_business_address"."is_deleted" IS 'Flag representing whether the object is deleted.';
COMMENT ON COLUMN "business_business_address"."deleted_at" IS 'Timestamp when the object was deleted.';
COMMENT ON COLUMN "business_business_address"."created_at" IS 'Timestamp when the record was created.';
COMMENT ON COLUMN "business_business_address"."updated_at" IS 'Timestamp when the record was last updated.';
COMMENT ON COLUMN "business_business_address"."city" IS 'city';
COMMENT ON COLUMN "business_business_address"."state" IS 'state';
COMMENT ON COLUMN "business_business_address"."country" IS 'country';
COMMENT ON COLUMN "business_business_address"."street_address" IS 'street address';
COMMENT ON COLUMN "business_business_address"."address_type" IS 'Address of the user.';
COMMENT ON COLUMN "business_business_address"."business_details_id" IS 'Business details ID associated with a user.';
COMMENT ON TABLE "business_business_address" IS 'Business address associated with a business user.';
CREATE TABLE IF NOT EXISTS "business_business_finance_log" (
    "id" UUID NOT NULL PRIMARY KEY,
    "is_deleted" BOOL NOT NULL DEFAULT False,
    "deleted_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "created_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "duration_type" VARCHAR(7) NOT NULL DEFAULT 'Month',
    "transaction_type" VARCHAR(7) NOT NULL DEFAULT 'INCOME',
    "amount" DECIMAL(5,5) NOT NULL,
    "business_details_id_id" UUID NOT NULL REFERENCES "business_business_details" ("id") ON DELETE CASCADE
);
COMMENT ON COLUMN "business_business_finance_log"."id" IS 'Unique ID associated with this instance.';
COMMENT ON COLUMN "business_business_finance_log"."is_deleted" IS 'Flag representing whether the object is deleted.';
COMMENT ON COLUMN "business_business_finance_log"."deleted_at" IS 'Timestamp when the object was deleted.';
COMMENT ON COLUMN "business_business_finance_log"."created_at" IS 'Timestamp when the record was created.';
COMMENT ON COLUMN "business_business_finance_log"."updated_at" IS 'Timestamp when the record was last updated.';
COMMENT ON COLUMN "business_business_finance_log"."duration_type" IS 'Duration of transaction duration.';
COMMENT ON COLUMN "business_business_finance_log"."transaction_type" IS 'Transaction type of person/business.';
COMMENT ON COLUMN "business_business_finance_log"."amount" IS 'Amount of money paid/spend in the transaction.';
COMMENT ON COLUMN "business_business_finance_log"."business_details_id_id" IS 'Business ID associated with this finance log.';
COMMENT ON TABLE "business_business_finance_log" IS 'Business Finance Log.';
CREATE TABLE IF NOT EXISTS "aerich" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "version" VARCHAR(255) NOT NULL,
    "app" VARCHAR(100) NOT NULL,
    "content" JSONB NOT NULL
);"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    """
    Revert the changes made by the upgrade script.

    Args:
    db (BaseDBAsyncClient): The database client.

    Returns:
    str: The SQL queries to be executed to revert the changes.
    """
    return """
        """
