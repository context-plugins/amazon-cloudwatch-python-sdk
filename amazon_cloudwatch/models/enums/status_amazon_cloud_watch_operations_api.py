from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonCloudWatchOperationsApi(str, Enum):
    """The current status of the import batch. Valid values are IN_PROGRESS, CANCELLED, COMPLETED and FAILED."""

    IN_PROGRESS = "IN_PROGRESS"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonCloudWatchOperationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonCloudWatchOperationsApi | str, open_enum_validator(StatusAmazonCloudWatchOperationsApi)
]
