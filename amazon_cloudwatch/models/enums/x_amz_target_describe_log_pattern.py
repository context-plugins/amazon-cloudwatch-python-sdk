from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLogPattern(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_LOG_PATTERN = "EC2WindowsBarleyService.DescribeLogPattern"

    __str__ = str.__str__


XAmzTargetDescribeLogPatternOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLogPattern | str, open_enum_validator(XAmzTargetDescribeLogPattern)
]
