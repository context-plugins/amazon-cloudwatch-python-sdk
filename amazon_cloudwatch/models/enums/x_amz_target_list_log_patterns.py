from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLogPatterns(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_LIST_LOG_PATTERNS = "EC2WindowsBarleyService.ListLogPatterns"

    __str__ = str.__str__


XAmzTargetListLogPatternsOrStr: TypeAlias = Annotated[
    XAmzTargetListLogPatterns | str, open_enum_validator(XAmzTargetListLogPatterns)
]
