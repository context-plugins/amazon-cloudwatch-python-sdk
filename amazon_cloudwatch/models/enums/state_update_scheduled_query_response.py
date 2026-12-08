from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateUpdateScheduledQueryResponse(str, Enum):
    """The state of the updated scheduled query."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StateUpdateScheduledQueryResponseOrStr: TypeAlias = Annotated[
    StateUpdateScheduledQueryResponse | str, open_enum_validator(StateUpdateScheduledQueryResponse)
]
