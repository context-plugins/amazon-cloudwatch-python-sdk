from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLogStream(str, Enum):
    LOGS_20140328_DELETE_LOG_STREAM = "Logs_20140328.DeleteLogStream"

    __str__ = str.__str__


XAmzTargetDeleteLogStreamOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLogStream | str, open_enum_validator(XAmzTargetDeleteLogStream)
]
