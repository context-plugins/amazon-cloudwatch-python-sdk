from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeImportTaskBatches(str, Enum):
    LOGS_20140328_DESCRIBE_IMPORT_TASK_BATCHES = "Logs_20140328.DescribeImportTaskBatches"

    __str__ = str.__str__


XAmzTargetDescribeImportTaskBatchesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeImportTaskBatches | str, open_enum_validator(XAmzTargetDescribeImportTaskBatches)
]
