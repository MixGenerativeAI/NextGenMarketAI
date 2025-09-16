"""Helper functions for managing the test database."""
import asyncpg


async def manage_db(command: str):
    """
    Execute a PostgreSQL command to manage the test database.

    Args:
        command (str): The SQL command to execute. This command should be a valid PostgreSQL command.

    Raises:
        asyncpg.exceptions.PostgresError: If the command fails for any reason other than the database not existing.

    """
    postgres_connection_url = "postgres://postgres:root@localhost:5432/postgres"
    conn = None
    try:
        conn = await asyncpg.connect(postgres_connection_url)
        await conn.execute(command)
    except asyncpg.exceptions.PostgresError as e:
        # Ignore errors for dropping non-existent databases
        if "does not exist" not in str(e):
            raise e
    finally:
        if conn:
            await conn.close()
