from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateListScheduledQueriesRequest(str, Enum):
    """Filter scheduled queries by state. Valid values are ENABLED and DISABLED. If not specified, all scheduled queries
    are returned."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StateListScheduledQueriesRequestOrStr: TypeAlias = Annotated[
    StateListScheduledQueriesRequest | str, open_enum_validator(StateListScheduledQueriesRequest)
]
