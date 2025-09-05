"""Tests for the AppUser model and its service."""
from administrator.services import AppUserService


def test_create_user():
    """Test creating a new user using AppUserService.create."""
    instance = AppUserService().create(
        data={"email": "test@tesddt.com", "password": "1234"}
    )
    assert instance.email == "test@tesddt.com"
