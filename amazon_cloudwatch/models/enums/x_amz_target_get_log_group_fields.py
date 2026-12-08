from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLogGroupFields(str, Enum):
    LOGS_20140328_GET_LOG_GROUP_FIELDS = "Logs_20140328.GetLogGroupFields"

    __str__ = str.__str__


XAmzTargetGetLogGroupFieldsOrStr: TypeAlias = Annotated[
    XAmzTargetGetLogGroupFields | str, open_enum_validator(XAmzTargetGetLogGroupFields)
]
