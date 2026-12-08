from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutDashboard(str, Enum):
    GRANITE_SERVICE_VERSION20100801_PUT_DASHBOARD = "GraniteServiceVersion20100801.PutDashboard"

    __str__ = str.__str__


XAmzTargetPutDashboardOrStr: TypeAlias = Annotated[
    XAmzTargetPutDashboard | str, open_enum_validator(XAmzTargetPutDashboard)
]
