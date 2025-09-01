"""
Create and configure the SQLModel database engine.

This module sets up the database engine required for interacting with the SQLite database file. It also
handles the proper path resolution and ensures compatibility across different operating systems. The
engine creation enables logging of SQL commands executed during runtime, aiding debugging and development.

Attributes:
    BASE_DIR (Path): Represents the absolute path of the directory where the current script is located.
    DB_FILE (Path): Denotes the resolved absolute path to the SQLite database file.
    DATABASE_URL (str): The URL connection string used to configure the SQLite database engine.
    engine (sqlalchemy.engine.base.Engine): The configured database engine connected to the SQLite database.
"""
from pathlib import Path

from sqlmodel import create_engine

BASE_DIR = Path(__file__).resolve().parent
DB_FILE = BASE_DIR / "nextgen.sqlite3"
DATABASE_URL = (
    f"sqlite:///{DB_FILE.as_posix()}"  # Forward slashes for Windows compatibility
)

engine = create_engine(DATABASE_URL, echo=True)
