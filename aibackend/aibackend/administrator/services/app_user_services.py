from administrator.repository import AppUserRepository
from common.services import BaseService


class AppUserService(BaseService):
    def __init__(self):
        super().__init__(AppUserRepository())
