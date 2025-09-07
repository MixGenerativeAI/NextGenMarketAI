from aibackend.settings.database import DatabaseInitializer

TORTOISE_ORM = DatabaseInitializer().generate_tortoise_orm_dict()
