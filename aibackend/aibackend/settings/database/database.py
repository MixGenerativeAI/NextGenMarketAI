"""
Set up database connection and session management for the application.

This module provides the configuration and utilities to connect to a SQLite database
and manage database sessions using SQLAlchemy and SQLModel. It defines constants for
the database file location, the database URL, and initializes the database engine
and session maker.
"""
from common.models.queryset import BaseSessionQuerySet
from sqlalchemy.orm import sessionmaker
from sqlmodel import create_engine

DATABASE_URL = "postgresql+psycopg2://postgres:root@localhost:5432/nextgen"
engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(
    autocommit=False, autoflush=False, bind=engine, class_=BaseSessionQuerySet
)
