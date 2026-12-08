from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListProblems(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_LIST_PROBLEMS = "EC2WindowsBarleyService.ListProblems"

    __str__ = str.__str__


XAmzTargetListProblemsOrStr: TypeAlias = Annotated[
    XAmzTargetListProblems | str, open_enum_validator(XAmzTargetListProblems)
]
