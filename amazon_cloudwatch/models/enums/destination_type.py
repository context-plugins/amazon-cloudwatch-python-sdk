from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DestinationType(str, Enum):
    """The type of destination for query results."""

    S3 = "S3"
    LOOKUP_TABLE = "LOOKUP_TABLE"

    __str__ = str.__str__


DestinationTypeOrStr: TypeAlias = Annotated[DestinationType | str, open_enum_validator(DestinationType)]
