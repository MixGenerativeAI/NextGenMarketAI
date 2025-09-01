"""This module defines the `BaseRepository` for managing common CRUD operations."""

import uuid
from typing import Any, Dict, Generic, List, Optional, Tuple, Type, TypeVar

from common.enums import LogFunctionStateEnum, LoggingLevelEnum
from common.logger import BaseLogger
from sqlalchemy import update
from sqlalchemy.orm import joinedload, selectinload

from aibackend.common.database_connection import DBSessionContext

T = TypeVar("T")


class BaseRepository(DBSessionContext, Generic[T]):
    """
    Provide generic CRUD repository functionality for a specified SQLAlchemy model.

    This class serves as a base repository for handling database operations such as create, read, update,
    delete, and bulk operations. It leverages SQLAlchemy for ORM operations and expects a model class to
    be specified as a parameter during initialization. Includes logging functionality for better
    tracking of operations and debugging purposes.

    :ivar model: The SQLAlchemy model class associated with this repository.
    :type model: Type[T]
    :ivar logger: Logger instance used for logging repository actions.
    :type logger: BaseLogger
    """

    def __init__(self, model: Type[T]) -> None:
        """
        Initialize the class with the specified model.

        The class serves as an initializer, taking a model as an input and setting it as an instance variable.
        It also initializes a logger, for instance, enabling logging functionality.

        :param
            model: The model instance to be passed to the class.
        :type
            model: Type[T]
        """
        super().__init__()
        self.model = model
        self.logger = BaseLogger(instance=self)

    def create(
        self,
        data: Dict[str, Any],
        created_by: Optional[str] = None,
    ) -> T:
        """
        Create a new instance of the specified model.

        This method initializes a new instance of the given model using the provided data dictionary. It also
        assigns the 'created_by' field of the instance if applicable, saves it to the database, and refreshes
        the instance to reflect the latest state from the database.

        :param
            data: A dictionary containing the data to initialize the object instance.
            created_by: Optional identifier of the user who created the instance.
        :return:
            The newly created and saved instance of the model.
        """
        self.logger.log_function(
            log_text=f"Creating new instance of {self.model.__name__} with data: {data}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.ENTRY,
        )
        instance = self.model(**data)

        if hasattr(instance, "created_by") and created_by:
            instance.created_by = created_by

        self.db.add(instance)
        self.handle_commit()
        self.db.refresh(instance)

        self.logger.log_function(
            log_text=f"Created instance of {self.model.__name__} with id: {instance.id}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        return instance

    def get_by_id(
        self,
        obj_id: uuid.UUID | str,
        select_related_fields: Optional[List[str]] = None,
        prefetch_related_fields: Optional[List[str]] = None,
    ) -> Optional[T]:
        """
        Retrieve an instance of the specified model by its ID.

        This method fetches an instance of the model associated with given `obj_id` from the database. It allows
        specifying fields for select-related and prefetch-related loading to optimize query performance by
        eagerly loading related data.

        :param
            obj_id: The unique identifier (UUID or string representation) of the instance to retrieve.
            select_related_fields: A list of related fields to load using joined-load strategy (optional).
            prefetch_related_fields: A list of related fields to load using select-in load strategy (optional).
        :return:
            The instance of the model associated with the given `obj_id`, or None if no instance is found.
        """
        self.logger.log_function(
            log_text=f"Retrieving instance of {self.model.__name__} with ID: {obj_id}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.ENTRY,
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
        """
        Retrieve all instances of a model with given filters.

        Retrieves a list of all instances of the specified model from the database that
        match the provided filtering criteria.

        :param
            filters: A dictionary specifying the filtering criteria to query the model.
        :return:
            A list of model instances that match the filtering criteria.
        """
        self.logger.log_function(
            log_text=f"Retrieving instances of {self.model.__name__} with filters: {filters}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.ENTRY,
        )
        queryset = self.db.query(self.model).filter_by(**filters)
        results = queryset.all()
        self.logger.log_function(
            log_text=f"Retrieved {len(results)} {self.model.__name__} instances.",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        return results

    def exists(self, filters: Dict[str, Any]) -> bool:
        """
        Check if a record exists in the database.

        This method queries the database using the given filters to determine if a record exists for the
        specified model. It uses the query and filter_by functionality provided by the database session
        to perform the lookup.

        :param
            filters: A dictionary of filter criteria used to query the database.
        :return: True if the record exists, otherwise False.
        """
        return self.db.query(self.model).filter_by(**filters).first() is not None

    def update(
        self,
        obj_id: uuid.UUID | str,
        data: Dict[str, Any],
        updated_by: Optional[str] = None,
    ) -> Optional[T]:
        """
        Update an instance of the model with provided data and identifier.

        This function updates an instance of the model identified by the given `obj_id` with the key-value pairs
        specified in `data`. If the `updated_by` parameter is provided and the model has a `last_updated_by`
        attribute, it updates that attribute as well. The method commits the changes to the database
        and refreshes the instance before returning it. Invalid fields in the `data` dictionary that are not
        part of the model's column attributes are skipped, and a warning is logged.

        :param
            obj_id: The unique identifier of the record to update.
            data: A dictionary containing key-value pairs to update in the record.
            updated_by: The identifier of the user making the update. Optional.
        :return:
            The updated model instance if successfully updated, or None if the instance does not exist.
        """
        self.logger.log_function(
            log_text=f"Updating instance of {self.model.__name__} with ID {obj_id} using data: {data}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.ENTRY,
        )
        instance = self.get_by_id(obj_id)
        if not instance:
            return None

        model_fields = {c.name for c in self.model.__table__.columns}
        for key, value in data.items():
            if key in model_fields:
                setattr(instance, key, value)
            else:
                self.logger.log_function(
                    log_text=f"Skipping invalid field {key} for {self.model.__name__}",
                    logger_type=LoggingLevelEnum.WARNING,
                    state=LogFunctionStateEnum.EXIT,
                )
        if hasattr(instance, "last_updated_by") and updated_by:
            instance.last_updated_by = updated_by
        self.db.add(instance)
        self.handle_commit()
        self.db.refresh(instance)
        self.logger.log_function(
            log_text=f"Updated instance of {self.model.__name__} with ID {obj_id}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        return instance

    def update_all(self, filters: Dict[str, Any], update_data: Dict[str, Any]) -> int:
        """
        Update all records in the database model based on the provided filters and update data.

        This method updates all the instances of the specified database model that match the given filters with the
        provided update data. It logs the operation details, executes the update statement, commits the transaction,
        and logs the result. Finally, it returns the count of updated records.

        :param
            filters: Dictionary containing filter conditions where keys are column names and values are the values
            to match.
            update_data: Dictionary containing the data to update where keys are column names and values are the
            new values to set.
        :return:
            The number of records updated in the database.
        """
        self.logger.log_function(
            log_text=f"Updating instance of {self.model.__name__} matching filters: {filters} with data: {update_data}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.ENTRY,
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
        self.logger.log_function(
            log_text=f"Updated {updated_count} {self.model.__name__} instances",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        return updated_count

    def update_or_create(
        self, data: Dict[str, Any], defaults: Optional[Dict[str, Any]]
    ) -> Tuple[T, bool]:
        """
        Update or create a database instance.

        This function attempts to update an existing database record or create a new one based on the provided
        data. If the instance exists, it updates it with the provided default values. If it does not exist, it
        creates a new instance with the combined data and default values. The method also handles database
        transaction commits and refreshes the instance after changes are made.

        :param
            data: The dictionary containing the identifying data to find or create the instance.
            defaults: An optional dictionary containing default data to either update an existing instance
                         or include when creating a new instance.
        :return:
            A tuple containing the instance of the database model and a boolean indicating whether the
                 instance was created (True) or updated (False).
        """
        self.logger.log_function(
            log_text=f"Updating or creating instance of {self.model.__name__} with data: {data} and default data: {defaults}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.ENTRY,
        )
        instance = self.db.query(self.model).filter_by(**data).first()
        created = False

        if instance:
            if defaults:
                for key, value in defaults.items():
                    setattr(instance, key, value)
        else:
            create_data = {**data, **(defaults or {})}
            instance = self.model(**create_data)
            created = True

        self.db.add(instance)
        self.handle_commit()
        self.db.refresh(instance)
        self.logger.log_function(
            log_text=(
                f"{'Created' if created else 'Updated'} {self.model.__name__} instance"
                f"with data: {data} and default data: {defaults}"
            ),
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        return instance, created

    def delete(self, obj_id: uuid.UUID | str) -> bool:
        """
        Delete an instance of the model based on the provided ID.

        Deletes the object corresponding to the given ID from the database. If the object does not exist,
        the function logs the absence and returns False. Otherwise, it removes the object, commits the
        changes to the database, and logs the successful deletion.

        :param
            obj_id: The ID of the object to be deleted. It can be a UUID or a string.
        :return:
            True if the object was successfully deleted, otherwise False.
        """
        self.logger.log_function(
            log_text=f"Deleting instance of {self.model.__name__} with ID: {obj_id}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.ENTRY,
        )
        instance = self.db.query(self.model).filter(self.model.id == obj_id).first()
        if not instance:
            self.logger.log_function(
                log_text=f"No instance found of {self.model.__name__} with ID: {obj_id}",
                logger_type=LoggingLevelEnum.DEBUG,
                state=LogFunctionStateEnum.EXIT,
            )
            return False
        self.db.delete(instance)
        self.handle_commit()
        self.logger.log_function(
            log_text=f"Deleted instance of {self.model.__name__} with ID: {obj_id}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        return True

    def get_or_create(
        self, data: Optional[Dict[str, Any]] = None, **lookup: Any
    ) -> Tuple[T, bool]:
        """
        Retrieve an existing instance or create a new one.

        This function attempts to retrieve an existing instance of the given model based on the specified lookup
        criteria. If no matching instance is found, a new instance is created using the provided data and lookup
        values, added to the database session, and committed. It returns the retrieved or newly created instance
        along with a boolean indicating whether the instance is new.

        :param
            data: Optional dictionary containing data to create a new instance if no match is found.
            lookup: Additional lookup parameters used to find an existing instance of the model.
        :return:
        A tuple containing the instance of the model and a boolean indicating if a new instance was created.
        """
        instance = self.db.query(self.model).filter_by(**lookup).first()
        if instance:
            self.logger.log_function(
                f"Retrieved existing {self.model.__name__} instance with ID: {instance.id}",
                logger_type=LoggingLevelEnum.DEBUG,
                state=LogFunctionStateEnum.ENTRY,
            )
            return instance, False

        instance = self.model(**{**lookup, **data})
        self.db.add(instance)
        self.handle_commit()
        self.db.refresh(instance)

        self.logger.log_function(
            f"Created new {self.model.__name__} instance with ID: {instance.id}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        return instance, True

    def bulk_create(self, instances: List[T]) -> None:
        """
        Perform a bulk creation of provided instances.

        This method takes a list of instances of a model and adds them to the database session in bulk. It
        logs the start and successful completion of the bulk creation operation using the application's
        logging functionality.

        :param
            instances: A list of model instances to be added to the database in bulk.
        """
        self.logger.log_function(
            f"Bulk creating {len(instances)} {self.model.__name__} instances",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.ENTRY,
        )
        self.db.add_all(instances)
        self.handle_commit()
        self.logger.log_function(
            f"Bulk created {len(instances)} {self.model.__name__} instances successfully",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )

    def bulk_update(self, instances: List[T], fields: List[str]) -> None:
        """
        Perform bulk update on a list of model instances using specified fields.

        This method updates multiple instances of a model in a database by providing the instances
        and the specific fields to be updated. Each instance's attribute values are mapped and updated
        in the database in a single operation for efficiency. After the update is executed, it commits
        the transaction and logs the operation.

        :param
            instances: A list of model instances to be updated.
            fields: A list of field names of the instances to be updated.
        """
        self.logger.log_function(
            f"Bulk updating {self.model.__name__} instances",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.ENTRY,
        )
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

        self.logger.log_function(
            f"Successfully bulk updated {len(mappings)} {self.model.__name__} instances",
            logger_type=LoggingLevelEnum.INFO,
            state=LogFunctionStateEnum.EXIT,
        )
