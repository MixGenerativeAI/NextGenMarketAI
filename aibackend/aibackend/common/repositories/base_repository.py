"""This module defines the `BaseRepository` for managing common CRUD operations."""
import uuid
from typing import (
    TYPE_CHECKING,
    Any,
    Dict,
    Generic,
    List,
    Optional,
    Tuple,
    Type,
    TypeVar,
)

from common.enums import LoggingLevelEnum
from common.logger import BaseLogger
from sqlalchemy import update
from sqlalchemy.orm import joinedload, selectinload

from aibackend.common.database_connection import DBSessionContext

if TYPE_CHECKING:
    from sqlalchemy.orm import Session

T = TypeVar("T")


class BaseRepository(DBSessionContext, Generic[T]):
    def __init__(self, db: "Session", model: Type[T]) -> None:
        super().__init__(db)
        self.model = model
        self.logger = BaseLogger(instance=self)

    def create(
        self,
        data: Dict[str, Any],
        created_by: Optional[str] = None,
    ) -> T:
        self.logger.log_function_entry(
            log_text=f"Creating new instance of {self.model.__name__} with data: {data}.",
            logger_type=LoggingLevelEnum.DEBUG,
        )
        instance = self.model(**data)

        if hasattr(instance, "created_by") and created_by:
            instance.created_by = created_by

        try:
            self.db.add(instance)
            self.handle_commit()
            self.db.refresh(instance)
            self.logger.log_function_entry(
                log_text=f"Created instance of{self.model.__name__} with id: {instance.id}.",
                logger_type=LoggingLevelEnum.DEBUG,
            )
            return instance
        except Exception as e:
            self.logger.log_function_entry(
                log_text=str(e), logger_type=LoggingLevelEnum.DEBUG
            )
            raise

    def get_by_id(
        self,
        obj_id: uuid.UUID | str,
        select_related_fields: Optional[List[str]] = None,
        prefetch_related_fields: Optional[List[str]] = None,
    ) -> Optional[T]:
        self.logger.log_function_entry(
            log_text=f"Retrieving instance of{self.model.__name__} with ID: {obj_id}.",
            logger_type=LoggingLevelEnum.DEBUG,
        )
        queryset = self.db.query(self.model)
        if select_related_fields:
            for field in select_related_fields:
                queryset = queryset.options(joinedload(field))
        if prefetch_related_fields:
            for field in prefetch_related_fields:
                queryset = queryset.options(selectinload(field))
        return queryset.filter(self.model.id == obj_id).first()

    def get_all(self, filters: Dict[str, Any]) -> List[T]:
        self.logger.log_function_entry(
            log_text=f"Retrieving instances of {self.model.__name__} with filters: {filters}.",
            logger_type=LoggingLevelEnum.DEBUG,
        )
        queryset = self.db.query(self.model).filter_by(**filters)
        results = queryset.all()
        self.logger.log_function_entry(
            log_text=f"Retrieved {len(results)} {self.model.__name__} instanceCreating new instance ofs.",
            logger_type=LoggingLevelEnum.DEBUG,
        )
        return results

    def exists(self, filters: Dict[str, Any]) -> bool:
        return self.db.query(self.model).filter_by(**filters).first() is not None

    def update(
        self,
        obj_id: uuid.UUID | str,
        data: Dict[str, Any],
        updated_by: Optional[str] = None,
    ) -> Optional[T]:
        self.logger.log_function_entry(
            log_text=f"Updating instance of {self.model.__name__} with ID {obj_id} using data: {data}.",
            logger_type=LoggingLevelEnum.DEBUG,
        )
        instance = self.get_by_id(obj_id)
        if not instance:
            return None

        model_fields = {c.name for c in self.model.__table__.columns}
        for key, value in data.items():
            if key in model_fields:
                setattr(instance, key, value)
            else:
                self.logger.log_function_entry(
                    log_text=f"Skipping invalid field {key} for {self.model.__name__}.",
                    logger_type=LoggingLevelEnum.WARNING,
                )

        if hasattr(instance, "last_updated_by") and updated_by:
            instance.last_updated_by = updated_by

        try:
            self.db.add(instance)
            self.handle_commit()
            self.db.refresh(instance)
        except Exception as e:
            self.logger.log_function_entry(
                log_text=f"Error while updating {self.model.__name__} with ID {obj_id}: {e}",
                logger_type=LoggingLevelEnum.ERROR,
            )
            return None
        self.logger.log_function_entry(
            log_text=f"Updated instance of {self.model.__name__} with ID {obj_id}.",
            logger_type=LoggingLevelEnum.DEBUG,
        )
        return instance

    def update_all(self, filters: Dict[str, Any], update_data: Dict[str, Any]) -> int:
        self.logger.log_function_entry(
            log_text=f"Updating instance of {self.model.__name__} matching filters: {filters} with data: {update_data}.",
            logger_type=LoggingLevelEnum.DEBUG,
        )
        stmt = (
            update(self.model)
            .where(
                *[getattr(self.model, key) == value for key, value in filters.items()]
            )
            .values(**update_data)
        )
        result = self.db.execute(stmt)
        updated_count = result.rowcount
        self.handle_commit()
        self.logger.log_function_entry(
            log_text=f"Updated {updated_count} {self.model.__name__} instances.",
            logger_type=LoggingLevelEnum.DEBUG,
        )
        return updated_count

    def update_or_create(self, data: Dict[str, Any] = None) -> Tuple[T, bool]:
        self.logger.log_function_entry(
            log_text=f"Updating or creating instance of {self.model.__name__} with data: {data}.",
            logger_type=LoggingLevelEnum.DEBUG,
        )
        instance = self.db.query(self.model).filter_by(**data).first()
        created = False

        if instance:
            for key, value in data.items():
                setattr(instance, key, value)
        else:
            instance = self.model(**data)
            created = True

        self.db.add(instance)
        self.db.commit()
        self.db.refresh(instance)
        self.logger.log_function_entry(
            log_text=(
                f"{'Created' if created else 'Updated'} {self.model.__name__} instance "
                f"with data: {data}."
            ),
            logger_type=LoggingLevelEnum.DEBUG,
        )
        return instance, created

    def delete(self, obj_id: uuid.UUID | str) -> bool:
        self.logger.log_function_entry(
            log_text=f"Deleting instance of {self.model.__name__} with ID: {obj_id}.",
            logger_type=LoggingLevelEnum.DEBUG,
        )
        instance = self.db.query(self.model).filter(self.model.id == obj_id).first()
        if not instance:
            return False
        self.db.delete(instance)
        self.db.commit()
        return True

    def get_or_create(
        self, data: Optional[Dict[str, Any]] = None, **lookup: Any
    ) -> Tuple[T, bool]:
        instance = self.db.query(self.model).filter_by(**lookup).first()
        if instance:
            self.logger.log_function_entry(
                f"Retrieved existing {self.model.__name__} instance with ID: {instance.id}",
                logger_type=LoggingLevelEnum.DEBUG,
            )
            return instance, False

        instance = self.model(**{**lookup, **data})
        self.db.add(instance)
        self.db.commit()
        self.db.refresh(instance)

        self.logger.log_function_entry(
            f"Created new {self.model.__name__} instance with ID: {instance.id}",
            logger_type=LoggingLevelEnum.DEBUG,
        )
        return instance, True

    def bulk_create(self, instances: List[T]) -> None:
        self.logger.log_function_entry(
            f"Bulk creating {len(instances)} {self.model.__name__} instances.",
            logger_type=LoggingLevelEnum.DEBUG,
        )
        try:
            self.db.add_all(instances)
            self.db.commit()
            self.logger.log_function_entry(
                f"Bulk created {len(instances)} {self.model.__name__} instances successfully.",
                logger_type=LoggingLevelEnum.DEBUG,
            )
        except Exception as e:
            self.db.rollback()
            self.logger.log_function_entry(
                f"Failed to bulk create {self.model.__name__} instances: {e}",
                logger_type=LoggingLevelEnum.ERROR,
            )
            raise

    def bulk_update(self, instances: List[T], fields: List[str]) -> None:
        self.logger.log_function_entry(
            f"Bulk updating {self.model.__name__} instances.",
            logger_type=LoggingLevelEnum.DEBUG,
        )
        try:
            # Convert instances into dicts for bulk_update_mappings
            mappings = []
            for instance in instances:
                update_data = {"id": instance.id}
                for field in fields:
                    if hasattr(instance, field):
                        update_data[field] = getattr(instance, field)
                mappings.append(update_data)

            if mappings:
                self.db.bulk_update_mappings(self.model, mappings)
                self.db.commit()

            self.logger.log_function_entry(
                f"Successfully bulk updated {len(mappings)} {self.model.__name__} instances.",
                logger_type=LoggingLevelEnum.INFO,
            )
        except Exception as e:
            self.db.rollback()
            self.logger.log_function_entry(
                f"Failed bulk update for {self.model.__name__}: {e}",
                logger_type=LoggingLevelEnum.ERROR,
            )
            raise
