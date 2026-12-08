from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateExportTask(str, Enum):
    LOGS_20140328_CREATE_EXPORT_TASK = "Logs_20140328.CreateExportTask"

    __str__ = str.__str__


XAmzTargetCreateExportTaskOrStr: TypeAlias = Annotated[
    XAmzTargetCreateExportTask | str, open_enum_validator(XAmzTargetCreateExportTask)
]
