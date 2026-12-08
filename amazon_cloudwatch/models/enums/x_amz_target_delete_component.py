from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteComponent(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_DELETE_COMPONENT = "EC2WindowsBarleyService.DeleteComponent"

    __str__ = str.__str__


XAmzTargetDeleteComponentOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteComponent | str, open_enum_validator(XAmzTargetDeleteComponent)
]
