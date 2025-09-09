"""Tests for the AppUser model and its service."""
import pytest
from administrator.services import AppUserService


@pytest.mark.asyncio
async def test_create_user():
    """Test creating a new user using AppUserService.create."""

    instance = await AppUserService().create(
        data={"email": "test@tesddt.com", "password": "1234"}
    )
    assert instance.email == "test@tesddt.com"
