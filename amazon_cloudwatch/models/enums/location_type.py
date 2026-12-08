from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LocationType(str, Enum):
    """Indicates whether this canary is the Primary or a Replica in the multi-location configuration."""

    PRIMARY = "Primary"
    REPLICA = "Replica"

    __str__ = str.__str__


LocationTypeOrStr: TypeAlias = Annotated[LocationType | str, open_enum_validator(LocationType)]
