from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetResourceMetricsConfiguration(str, Enum):
    GRANITE_SERVICE_VERSION20100801_GET_RESOURCE_METRICS_CONFIGURATION = "GraniteServiceVersion20100801.GetResourceMetricsConfiguration"

    __str__ = str.__str__


XAmzTargetGetResourceMetricsConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetResourceMetricsConfiguration | str, open_enum_validator(XAmzTargetGetResourceMetricsConfiguration)
]
