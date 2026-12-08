from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeImportTasks(str, Enum):
    LOGS_20140328_DESCRIBE_IMPORT_TASKS = "Logs_20140328.DescribeImportTasks"

    __str__ = str.__str__


XAmzTargetDescribeImportTasksOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeImportTasks | str, open_enum_validator(XAmzTargetDescribeImportTasks)
]
