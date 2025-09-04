from administrator.models import AppUser
from common.repositories import BaseRepository


class AppUserRepository(BaseRepository):
    def __init__(self):
        super().__init__(AppUser)
