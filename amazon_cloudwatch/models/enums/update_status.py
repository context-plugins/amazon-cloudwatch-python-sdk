from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateStatus(str, Enum):
    """The status of the problem. Arguments can be passed for only problems that show a status of RECOVERING."""

    RESOLVED = "RESOLVED"

    __str__ = str.__str__


UpdateStatusOrStr: TypeAlias = Annotated[UpdateStatus | str, open_enum_validator(UpdateStatus)]
