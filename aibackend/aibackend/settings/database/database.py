"""
Set up database connection and session management for the application.

This module provides the configuration and utilities to connect to a SQLite database
and manage database sessions using SQLAlchemy and SQLModel. It defines constants for
the database file location, the database URL, and initializes the database engine
and session maker.
"""
from pathlib import Path

from sqlalchemy.orm import Session, sessionmaker
from sqlmodel import create_engine

BASE_DIR = Path(__file__).resolve().parent
DB_FILE = "../../nextgen.sqlite3"
DATABASE_URL = f"sqlite:///{DB_FILE}"  # Forward slashes for Windows compatibility
engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(
    autocommit=False, autoflush=False, bind=engine, class_=Session
)
