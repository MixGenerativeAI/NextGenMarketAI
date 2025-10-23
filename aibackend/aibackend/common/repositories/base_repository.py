"""This module defines the `BaseRepository` for managing common CRUD operations."""
import uuid
from typing import Any, Dict, Generic, List, Optional, Tuple, Type, TypeVar

from tortoise.exceptions import DoesNotExist

from aibackend.common.enums import LogFunctionStateEnum, LoggingLevelEnum
from aibackend.common.logger import BaseLogger

T = TypeVar("T")


class BaseRepository(Generic[T]):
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
        self.manager = model

    async def create_instance(
        self,
        data: Dict[str, Any],
        created_by: Optional[str] = None,
        defaults: Optional[Dict[str, Any]] = None,
    ) -> T:
        """
        Create a new instance of the specified model.

        This method initializes a new instance of the given model using the provided data dictionary. It also
        assigns the 'created_by' field of the instance if applicable, saves it to the database, and refreshes
        the instance to reflect the latest state from the database.

        :param
            data: A dictionary containing the data to initialize the object instance.
            created_by: Optional identifier of the user who created the instance.
            defaults: Optional dictionary containing the default values to initialize the instance.
        :return:
            The newly created and saved instance of the model.
        """
        self.logger.log_function(
            log_text=f"Creating new instance of {self.model.__name__} with data: {data} and defaults: {defaults}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.ENTRY,
        )
        values = {**data, **(defaults or {})}
        instance = await self.model.create(**values)
        if hasattr(instance, "created_by") and created_by:
            instance.created_by = created_by

        self.logger.log_function(
            log_text=f"Created instance of {self.model.__name__} with id: {instance.id}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        return instance

    async def get_by_id(
        self,
        obj_id: uuid.UUID | str,
    ) -> Optional[T]:
        """
        Retrieve an instance of the specified model by its ID.

        This method fetches an instance of the model associated with given `obj_id` from the database.

        :param
            obj_id: The unique identifier (UUID or string representation) of the instance to retrieve.
        :return:
            The instance of the model associated with the given `obj_id`, or None if no instance is found.
        """
        self.logger.log_function(
            log_text=f"Retrieving instance of {self.model.__name__} with ID: {obj_id}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.ENTRY,
        )
        try:
            instance = await self.model.get(id=obj_id)
            return instance
        except DoesNotExist:
            raise DoesNotExist

    async def get_all(
        self,
        filters: Dict[str, Any],
        fetch_related: List = None,
        only_fields: List = None,
    ) -> List[T]:
        """
        Retrieve all instances of a model with given filters.

        Retrieves a list of all instances of the specified model from the database that
        match the provided filtering criteria.

        :param
            filters: A dictionary specifying the filtering criteria to query the model.
        :return:
            A list of model instances that match the filtering criteria.
        """
        filters = {k: v for k, v in filters.items() if v is not None}
        self.logger.log_function(
            log_text=f"Retrieving instances of {self.model.__name__}",
            logger_type=LoggingLevelEnum.INFO,
            arguments={
                "filters": filters,
                "only_fields": only_fields,
                "related": fetch_related,
            },
            state=LogFunctionStateEnum.ENTRY,
        )
        queryset = self.model.filter(**filters)
        if only_fields:
            queryset = (
                queryset.values_list(*only_fields, flat=True)
                if len(only_fields) == 1
                else queryset.values(*only_fields)
            )
        if fetch_related:
            queryset = queryset.prefetch_related(*fetch_related)
        self.logger.log_function(
            log_text=f"Retrieved {self.model.__name__} instances",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        return queryset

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
        return self.model.filter(**filters).exists()

    async def update(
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
        instance = await self.get_by_id(obj_id)
        if not instance:
            return None

        for key, value in data.items():
            setattr(instance, key, value)

        if hasattr(instance, "updated_by") and updated_by:
            setattr(instance, "updated_by", updated_by)

        await instance.save(update_fields=list(data.keys()))

        self.logger.log_function(
            log_text=f"Updated instance of {self.model.__name__} with ID {obj_id}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        return instance

    async def update_all(
        self, filters: Dict[str, Any], update_data: Dict[str, Any]
    ) -> int:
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
        queryset = await self.get_all(**filters)
        updated_count = await queryset.update(**update_data)
        self.logger.log_function(
            log_text=f"Updated {updated_count} {self.model.__name__} instances",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        return updated_count

    async def update_or_create(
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
        instance = await (await self.get_all(filters=data)).first()
        created = False

        if instance:
            update_fields = []
            for key, value in defaults.items():
                field = instance._meta.fields_map.get(key)
                if field and field.__class__.__name__ == "ForeignKeyFieldInstance":
                    setattr(instance, f"{key}_id", value.id if value else None)
                    update_fields.append(f"{key}_id")
                else:
                    setattr(instance, key, value)
                    update_fields.append(key)
            await instance.save(update_fields=update_fields)
        else:
            instance = await self.create_instance(data=data, defaults=defaults)
            created = True
        self.logger.log_function(
            log_text=(
                f"{'Created' if created else 'Updated'} {self.model.__name__} instance"
                f" with data: {data} and default data: {defaults}"
            ),
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        return instance, created

    async def delete(self, obj_id: uuid.UUID | str) -> bool:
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
        instance = await self.get_by_id(obj_id)
        await instance.delete()
        self.logger.log_function(
            log_text=f"Deleted instance of {self.model.__name__} with ID: {obj_id}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        return True

    async def get_or_create(
        self, data: Optional[Dict[str, Any]] = None
    ) -> Tuple[T, bool]:
        """
        Retrieve an existing instance or create a new one.

        This function attempts to retrieve an existing instance of the given model based on the specified lookup
        criteria. If no matching instance is found, a new instance is created using the provided data and lookup
        values, added to the database session, and committed. It returns the retrieved or newly created instance
        along with a boolean indicating whether the instance is new.

        :param
            data: Optional dictionary containing data to create a new instance if no match is found.
        :return:
        A tuple containing the instance of the model and a boolean indicating if a new instance was created.
        """
        instance = await self.get_all(filters=data).first()
        if instance:
            self.logger.log_function(
                f"Retrieved existing {self.model.__name__} instance with ID: {instance.id}",
                logger_type=LoggingLevelEnum.DEBUG,
                state=LogFunctionStateEnum.ENTRY,
            )
            return instance, False

        instance = await self.create_instance(data)

        self.logger.log_function(
            f"Created new {self.model.__name__} instance with ID: {instance.id}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        return instance, True

    async def bulk_create_instances(self, instances: List[T]) -> None:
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
        await self.model.bulk_create(instances)
        self.logger.log_function(
            f"Bulk created {len(instances)} {self.model.__name__} instances successfully",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )

    async def bulk_update_instances(
        self, instances: List[T], fields: List[str]
    ) -> None:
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
        await self.model.bulk_update(instances, fields=fields)

        self.logger.log_function(
            f"Successfully bulk updated {self.model.__name__} instances",
            logger_type=LoggingLevelEnum.INFO,
            state=LogFunctionStateEnum.EXIT,
        )
