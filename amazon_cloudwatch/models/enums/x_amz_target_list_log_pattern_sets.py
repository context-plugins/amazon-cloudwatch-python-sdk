from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLogPatternSets(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_LIST_LOG_PATTERN_SETS = "EC2WindowsBarleyService.ListLogPatternSets"

    __str__ = str.__str__


XAmzTargetListLogPatternSetsOrStr: TypeAlias = Annotated[
    XAmzTargetListLogPatternSets | str, open_enum_validator(XAmzTargetListLogPatternSets)
]
