from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateWorkload(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_UPDATE_WORKLOAD = "EC2WindowsBarleyService.UpdateWorkload"

    __str__ = str.__str__


XAmzTargetUpdateWorkloadOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateWorkload | str, open_enum_validator(XAmzTargetUpdateWorkload)
]
