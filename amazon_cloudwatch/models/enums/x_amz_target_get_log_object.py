from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLogObject(str, Enum):
    LOGS_20140328_GET_LOG_OBJECT = "Logs_20140328.GetLogObject"

    __str__ = str.__str__


XAmzTargetGetLogObjectOrStr: TypeAlias = Annotated[
    XAmzTargetGetLogObject | str, open_enum_validator(XAmzTargetGetLogObject)
]
