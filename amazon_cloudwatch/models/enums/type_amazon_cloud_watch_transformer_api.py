from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonCloudWatchTransformerApi(str, Enum):
    """The type to convert the field value to. Valid values are integer, double, string and boolean."""

    BOOLEAN = "boolean"
    INTEGER = "integer"
    DOUBLE = "double"
    STRING = "string"

    __str__ = str.__str__


TypeAmazonCloudWatchTransformerApiOrStr: TypeAlias = Annotated[
    TypeAmazonCloudWatchTransformerApi | str, open_enum_validator(TypeAmazonCloudWatchTransformerApi)
]
