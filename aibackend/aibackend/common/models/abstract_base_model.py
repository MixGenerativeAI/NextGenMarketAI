"""
Provide an abstract base class for models using SQLModel.

This class serves as a base for creating other models leveraging SQLModel. It includes configurations
to control specific behaviors and functionality of the derived models. Developers can extend this base
class to inherit common properties and behaviors defined here.
"""
from sqlmodel import SQLModel


class AbstractBaseModel(SQLModel):
    """
    Provide an abstract base class for models using SQLModel.

    This class serves as a base for creating other models leveraging SQLModel. It includes configurations to control
    specific behaviors and functionality of the derived models. Developers can extend this base class to inherit
    common properties and behaviors defined here.

    :ivar Config: Nested configuration class for specifying settings and features of the base model.
    :ivar ConfigDict: Dictionary-like configuration class for additional properties.
    """

    class Config:
        """
        Configure settings and options for specific functionalities.

        This class provides configuration options to adjust behaviors or features as required by the application.

        :ivar arbitrary_types_allowed: Indicates whether arbitrary types are permitted in the configuration.
        """

        arbitrary_types_allowed = True

    class ConfigDict:
        """
        Provide configuration through a dictionary-like interface.

        This class allows for defining and storing configuration properties. It serves as a container for
        key-value pairs and might extend functionality with additional methods as required by the use-case.

        :ivar table: Indicates whether table configuration is enabled or not.
        """

        table = False
