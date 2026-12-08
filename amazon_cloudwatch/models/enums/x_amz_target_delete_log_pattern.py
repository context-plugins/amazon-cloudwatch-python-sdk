from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLogPattern(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_DELETE_LOG_PATTERN = "EC2WindowsBarleyService.DeleteLogPattern"

    __str__ = str.__str__


XAmzTargetDeleteLogPatternOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLogPattern | str, open_enum_validator(XAmzTargetDeleteLogPattern)
]
