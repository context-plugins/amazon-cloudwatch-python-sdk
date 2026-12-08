from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeComponent(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_COMPONENT = "EC2WindowsBarleyService.DescribeComponent"

    __str__ = str.__str__


XAmzTargetDescribeComponentOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeComponent | str, open_enum_validator(XAmzTargetDescribeComponent)
]
