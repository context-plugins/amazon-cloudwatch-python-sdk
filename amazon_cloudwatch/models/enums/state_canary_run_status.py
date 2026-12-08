from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateCanaryRunStatus(str, Enum):
    """The current state of the run."""

    RUNNING = "RUNNING"
    PASSED = "PASSED"
    FAILED = "FAILED"

    __str__ = str.__str__


StateCanaryRunStatusOrStr: TypeAlias = Annotated[StateCanaryRunStatus | str, open_enum_validator(StateCanaryRunStatus)]
