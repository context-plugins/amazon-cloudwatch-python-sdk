from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorType(str, Enum):
    """The type of error that caused the rejection of the entity when calling PutLogEvents."""

    INVALID_ENTITY = "InvalidEntity"
    INVALID_TYPE_VALUE = "InvalidTypeValue"
    INVALID_KEY_ATTRIBUTES = "InvalidKeyAttributes"
    INVALID_ATTRIBUTES = "InvalidAttributes"
    ENTITY_SIZE_TOO_LARGE = "EntitySizeTooLarge"
    UNSUPPORTED_LOG_GROUP_TYPE = "UnsupportedLogGroupType"
    MISSING_REQUIRED_FIELDS = "MissingRequiredFields"

    __str__ = str.__str__


ErrorTypeOrStr: TypeAlias = Annotated[ErrorType | str, open_enum_validator(ErrorType)]
