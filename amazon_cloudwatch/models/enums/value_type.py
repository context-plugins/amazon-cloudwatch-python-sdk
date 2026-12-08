from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueType(str, Enum):
    """The data type of the configuration value. Valid values are string, boolean, int, double, and long."""

    STRING = "string"
    BOOLEAN = "boolean"
    INT = "int"
    DOUBLE = "double"
    LONG = "long"

    __str__ = str.__str__


ValueTypeOrStr: TypeAlias = Annotated[ValueType | str, open_enum_validator(ValueType)]
