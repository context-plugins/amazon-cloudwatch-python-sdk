from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateCanaryStatus(str, Enum):
    """The current state of the canary."""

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


StateCanaryStatusOrStr: TypeAlias = Annotated[StateCanaryStatus | str, open_enum_validator(StateCanaryStatus)]
