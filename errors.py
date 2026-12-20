class BaseAppException(Exception):
    """The base class of all TDL Errors"""

class TDL_AttributeError(BaseAppException):
    """Errors referred to exceptions in task and collection attributes(names, descriptions)"""

class TDL_ObjectNotFoundError(BaseAppException):
    """Errors referred to objects that do not exist in the database."""

class TDL_ObjectDuplicationError(BaseAppException):
    """Errors referred to object duplication and repetition such as Task objects and Collection objects."""

class TDL_CollectionFullError(BaseAppException):
    """Raised when we call the createTask() function in the Collection class when the class is full."""

class TDL_InvalidInputError(BaseAppException):
    """Errors referred to invalid user inputs."""

class TDL_ActionNotFoundError(BaseAppException):
    """Errors referred to actions that do not exist."""

class TDL_DefaultCollectionError(BaseAppException):
    """Errors referred to the default collection."""