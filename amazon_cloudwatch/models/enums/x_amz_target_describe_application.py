from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeApplication(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_APPLICATION = "EC2WindowsBarleyService.DescribeApplication"

    __str__ = str.__str__


XAmzTargetDescribeApplicationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeApplication | str, open_enum_validator(XAmzTargetDescribeApplication)
]
