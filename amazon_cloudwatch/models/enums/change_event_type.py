from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChangeEventType(str, Enum):
    """The type of change event that occurred, such as DEPLOYMENT."""

    DEPLOYMENT = "DEPLOYMENT"
    CONFIGURATION = "CONFIGURATION"

    __str__ = str.__str__


ChangeEventTypeOrStr: TypeAlias = Annotated[ChangeEventType | str, open_enum_validator(ChangeEventType)]
