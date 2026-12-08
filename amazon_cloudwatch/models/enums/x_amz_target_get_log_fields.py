from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLogFields(str, Enum):
    LOGS_20140328_GET_LOG_FIELDS = "Logs_20140328.GetLogFields"

    __str__ = str.__str__


XAmzTargetGetLogFieldsOrStr: TypeAlias = Annotated[
    XAmzTargetGetLogFields | str, open_enum_validator(XAmzTargetGetLogFields)
]
