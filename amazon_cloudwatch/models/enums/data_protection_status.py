from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataProtectionStatus(str, Enum):
    """Displays whether this log group has a protection policy, or whether it had one in the past. For more information,
    see PutDataProtectionPolicy."""

    ACTIVATED = "ACTIVATED"
    DELETED = "DELETED"
    ARCHIVED = "ARCHIVED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


DataProtectionStatusOrStr: TypeAlias = Annotated[DataProtectionStatus | str, open_enum_validator(DataProtectionStatus)]
