from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListWorkloads(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_LIST_WORKLOADS = "EC2WindowsBarleyService.ListWorkloads"

    __str__ = str.__str__


XAmzTargetListWorkloadsOrStr: TypeAlias = Annotated[
    XAmzTargetListWorkloads | str, open_enum_validator(XAmzTargetListWorkloads)
]
