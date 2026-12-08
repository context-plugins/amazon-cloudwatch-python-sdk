from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeWorkload(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_WORKLOAD = "EC2WindowsBarleyService.DescribeWorkload"

    __str__ = str.__str__


XAmzTargetDescribeWorkloadOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeWorkload | str, open_enum_validator(XAmzTargetDescribeWorkload)
]
