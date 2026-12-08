from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonCloudWatchSourceApi(str, Enum):
    """The current status of the data source association."""

    ACTIVE = "ACTIVE"
    UNHEALTHY = "UNHEALTHY"
    FAILED = "FAILED"
    DATA_SOURCE_DELETE_IN_PROGRESS = "DATA_SOURCE_DELETE_IN_PROGRESS"

    __str__ = str.__str__


StatusAmazonCloudWatchSourceApiOrStr: TypeAlias = Annotated[
    StatusAmazonCloudWatchSourceApi | str, open_enum_validator(StatusAmazonCloudWatchSourceApi)
]
