from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CanaryState(str, Enum):
    """The current state of the canary in this replica location."""

    CREATING = "CREATING"
    READY = "READY"
    STARTING = "STARTING"
    RUNNING = "RUNNING"
    UPDATING = "UPDATING"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"
    ERROR = "ERROR"
    DELETING = "DELETING"

    __str__ = str.__str__


CanaryStateOrStr: TypeAlias = Annotated[CanaryState | str, open_enum_validator(CanaryState)]
