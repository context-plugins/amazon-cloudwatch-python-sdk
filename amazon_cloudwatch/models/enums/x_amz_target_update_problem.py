from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateProblem(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_UPDATE_PROBLEM = "EC2WindowsBarleyService.UpdateProblem"

    __str__ = str.__str__


XAmzTargetUpdateProblemOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateProblem | str, open_enum_validator(XAmzTargetUpdateProblem)
]
