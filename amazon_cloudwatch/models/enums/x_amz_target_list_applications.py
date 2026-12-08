from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListApplications(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_LIST_APPLICATIONS = "EC2WindowsBarleyService.ListApplications"

    __str__ = str.__str__


XAmzTargetListApplicationsOrStr: TypeAlias = Annotated[
    XAmzTargetListApplications | str, open_enum_validator(XAmzTargetListApplications)
]
