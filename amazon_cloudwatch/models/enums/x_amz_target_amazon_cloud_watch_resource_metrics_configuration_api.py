from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApi(str, Enum):
    GRANITE_SERVICE_VERSION20100801_CREATE_RESOURCE_METRICS_CONFIGURATION = "GraniteServiceVersion20100801.CreateResourceMetricsConfiguration"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApi | str,
    open_enum_validator(XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApi),
]
