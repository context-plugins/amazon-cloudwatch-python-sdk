from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLogRecord(str, Enum):
    LOGS_20140328_GET_LOG_RECORD = "Logs_20140328.GetLogRecord"

    __str__ = str.__str__


XAmzTargetGetLogRecordOrStr: TypeAlias = Annotated[
    XAmzTargetGetLogRecord | str, open_enum_validator(XAmzTargetGetLogRecord)
]
