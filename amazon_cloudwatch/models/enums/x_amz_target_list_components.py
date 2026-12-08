from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListComponents(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_LIST_COMPONENTS = "EC2WindowsBarleyService.ListComponents"

    __str__ = str.__str__


XAmzTargetListComponentsOrStr: TypeAlias = Annotated[
    XAmzTargetListComponents | str, open_enum_validator(XAmzTargetListComponents)
]
