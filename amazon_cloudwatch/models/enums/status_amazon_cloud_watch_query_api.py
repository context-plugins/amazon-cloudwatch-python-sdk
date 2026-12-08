from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonCloudWatchQueryApi(str, Enum):
    """Limits the returned queries to only those that have the specified status. Valid values are Cancelled, Complete,
    Failed, Running, and Scheduled."""

    SCHEDULED = "Scheduled"
    RUNNING = "Running"
    COMPLETE = "Complete"
    FAILED = "Failed"
    CANCELLED = "Cancelled"
    TIMEOUT = "Timeout"
    UNKNOWN = "Unknown"

    __str__ = str.__str__


StatusAmazonCloudWatchQueryApiOrStr: TypeAlias = Annotated[
    StatusAmazonCloudWatchQueryApi | str, open_enum_validator(StatusAmazonCloudWatchQueryApi)
]
