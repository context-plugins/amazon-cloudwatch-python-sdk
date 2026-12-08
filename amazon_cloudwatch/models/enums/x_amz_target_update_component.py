from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateComponent(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_UPDATE_COMPONENT = "EC2WindowsBarleyService.UpdateComponent"

    __str__ = str.__str__


XAmzTargetUpdateComponentOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateComponent | str, open_enum_validator(XAmzTargetUpdateComponent)
]
