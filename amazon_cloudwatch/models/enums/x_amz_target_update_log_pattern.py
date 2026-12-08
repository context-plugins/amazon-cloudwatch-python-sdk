from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLogPattern(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_UPDATE_LOG_PATTERN = "EC2WindowsBarleyService.UpdateLogPattern"

    __str__ = str.__str__


XAmzTargetUpdateLogPatternOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLogPattern | str, open_enum_validator(XAmzTargetUpdateLogPattern)
]
