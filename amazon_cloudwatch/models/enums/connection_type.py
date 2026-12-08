from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionType(str, Enum):
    """The type of connection between the nodes, indicating the nature of the relationship."""

    INDIRECT = "INDIRECT"
    DIRECT = "DIRECT"

    __str__ = str.__str__


ConnectionTypeOrStr: TypeAlias = Annotated[ConnectionType | str, open_enum_validator(ConnectionType)]
