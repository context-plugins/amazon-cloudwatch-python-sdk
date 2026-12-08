from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImportStatusDescribeImportTasksRequest(str, Enum):
    """Optional filter to list imports by their status. Valid values are IN_PROGRESS, CANCELLED, COMPLETED and
    FAILED."""

    IN_PROGRESS = "IN_PROGRESS"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


ImportStatusDescribeImportTasksRequestOrStr: TypeAlias = Annotated[
    ImportStatusDescribeImportTasksRequest | str, open_enum_validator(ImportStatusDescribeImportTasksRequest)
]
