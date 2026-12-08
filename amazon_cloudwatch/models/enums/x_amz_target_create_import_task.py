from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateImportTask(str, Enum):
    LOGS_20140328_CREATE_IMPORT_TASK = "Logs_20140328.CreateImportTask"

    __str__ = str.__str__


XAmzTargetCreateImportTaskOrStr: TypeAlias = Annotated[
    XAmzTargetCreateImportTask | str, open_enum_validator(XAmzTargetCreateImportTask)
]
