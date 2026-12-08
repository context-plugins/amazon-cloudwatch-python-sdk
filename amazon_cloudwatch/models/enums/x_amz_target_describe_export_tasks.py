from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeExportTasks(str, Enum):
    LOGS_20140328_DESCRIBE_EXPORT_TASKS = "Logs_20140328.DescribeExportTasks"

    __str__ = str.__str__


XAmzTargetDescribeExportTasksOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeExportTasks | str, open_enum_validator(XAmzTargetDescribeExportTasks)
]
