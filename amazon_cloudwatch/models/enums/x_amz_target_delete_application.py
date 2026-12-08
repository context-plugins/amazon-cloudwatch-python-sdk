from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteApplication(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_DELETE_APPLICATION = "EC2WindowsBarleyService.DeleteApplication"

    __str__ = str.__str__


XAmzTargetDeleteApplicationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteApplication | str, open_enum_validator(XAmzTargetDeleteApplication)
]
