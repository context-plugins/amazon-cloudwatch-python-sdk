from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateUpdateScheduledQueryRequest(str, Enum):
    """The updated state of the scheduled query."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StateUpdateScheduledQueryRequestOrStr: TypeAlias = Annotated[
    StateUpdateScheduledQueryRequest | str, open_enum_validator(StateUpdateScheduledQueryRequest)
]
