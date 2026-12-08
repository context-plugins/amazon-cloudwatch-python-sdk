from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateApplication(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_UPDATE_APPLICATION = "EC2WindowsBarleyService.UpdateApplication"

    __str__ = str.__str__


XAmzTargetUpdateApplicationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateApplication | str, open_enum_validator(XAmzTargetUpdateApplication)
]
