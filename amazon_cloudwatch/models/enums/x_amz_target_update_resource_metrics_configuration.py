from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateResourceMetricsConfiguration(str, Enum):
    GRANITE_SERVICE_VERSION20100801_UPDATE_RESOURCE_METRICS_CONFIGURATION = "GraniteServiceVersion20100801.UpdateResourceMetricsConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateResourceMetricsConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateResourceMetricsConfiguration | str,
    open_enum_validator(XAmzTargetUpdateResourceMetricsConfiguration),
]
