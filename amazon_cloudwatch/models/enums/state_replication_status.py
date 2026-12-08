from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateReplicationStatus(str, Enum):
    """The replication state of the replica. Valid values are InProgress, InSync, and Inconsistent."""

    IN_PROGRESS = "InProgress"
    IN_SYNC = "InSync"
    INCONSISTENT = "Inconsistent"

    __str__ = str.__str__


StateReplicationStatusOrStr: TypeAlias = Annotated[
    StateReplicationStatus | str, open_enum_validator(StateReplicationStatus)
]
