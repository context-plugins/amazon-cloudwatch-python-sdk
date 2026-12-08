from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDashboard(str, Enum):
    GRANITE_SERVICE_VERSION20100801_GET_DASHBOARD = "GraniteServiceVersion20100801.GetDashboard"

    __str__ = str.__str__


XAmzTargetGetDashboardOrStr: TypeAlias = Annotated[
    XAmzTargetGetDashboard | str, open_enum_validator(XAmzTargetGetDashboard)
]
