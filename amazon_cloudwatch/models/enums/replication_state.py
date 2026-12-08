from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReplicationState(str, Enum):
    """The overall replication state of the canary across all replica locations. This field is present only for the
    primary location canary. Valid values are InProgress, InSync, and Inconsistent."""

    IN_PROGRESS = "InProgress"
    IN_SYNC = "InSync"
    INCONSISTENT = "Inconsistent"

    __str__ = str.__str__


ReplicationStateOrStr: TypeAlias = Annotated[ReplicationState | str, open_enum_validator(ReplicationState)]
