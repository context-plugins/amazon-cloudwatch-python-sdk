from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDashboards(str, Enum):
    GRANITE_SERVICE_VERSION20100801_LIST_DASHBOARDS = "GraniteServiceVersion20100801.ListDashboards"

    __str__ = str.__str__


XAmzTargetListDashboardsOrStr: TypeAlias = Annotated[
    XAmzTargetListDashboards | str, open_enum_validator(XAmzTargetListDashboards)
]
