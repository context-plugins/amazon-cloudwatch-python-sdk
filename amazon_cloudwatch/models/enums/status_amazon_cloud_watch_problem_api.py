from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonCloudWatchProblemApi(str, Enum):
    """The status of the problem."""

    IGNORE = "IGNORE"
    RESOLVED = "RESOLVED"
    PENDING = "PENDING"
    RECURRING = "RECURRING"
    RECOVERING = "RECOVERING"

    __str__ = str.__str__


StatusAmazonCloudWatchProblemApiOrStr: TypeAlias = Annotated[
    StatusAmazonCloudWatchProblemApi | str, open_enum_validator(StatusAmazonCloudWatchProblemApi)
]
