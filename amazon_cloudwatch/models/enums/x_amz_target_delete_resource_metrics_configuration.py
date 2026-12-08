from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteResourceMetricsConfiguration(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DELETE_RESOURCE_METRICS_CONFIGURATION = "GraniteServiceVersion20100801.DeleteResourceMetricsConfiguration"

    __str__ = str.__str__


XAmzTargetDeleteResourceMetricsConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteResourceMetricsConfiguration | str,
    open_enum_validator(XAmzTargetDeleteResourceMetricsConfiguration),
]
