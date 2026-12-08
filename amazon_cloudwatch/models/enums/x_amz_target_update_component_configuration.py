from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateComponentConfiguration(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_UPDATE_COMPONENT_CONFIGURATION = "EC2WindowsBarleyService.UpdateComponentConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateComponentConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateComponentConfiguration | str, open_enum_validator(XAmzTargetUpdateComponentConfiguration)
]
