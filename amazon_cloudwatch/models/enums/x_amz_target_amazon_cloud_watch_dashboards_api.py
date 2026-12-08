from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchDashboardsApi(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DELETE_DASHBOARDS = "GraniteServiceVersion20100801.DeleteDashboards"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchDashboardsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchDashboardsApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchDashboardsApi)
]
