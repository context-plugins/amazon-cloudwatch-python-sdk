from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCodeAmazonCloudWatchExportTaskApi(str, Enum):
    """The status code of the export task. Specifying a status code filters the results to zero or more export tasks."""

    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    PENDING = "PENDING"
    PENDING_CANCEL = "PENDING_CANCEL"
    RUNNING = "RUNNING"

    __str__ = str.__str__


StatusCodeAmazonCloudWatchExportTaskApiOrStr: TypeAlias = Annotated[
    StatusCodeAmazonCloudWatchExportTaskApi | str, open_enum_validator(StatusCodeAmazonCloudWatchExportTaskApi)
]
