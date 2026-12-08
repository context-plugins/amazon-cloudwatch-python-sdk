from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLogStreams(str, Enum):
    LOGS_20140328_DESCRIBE_LOG_STREAMS = "Logs_20140328.DescribeLogStreams"

    __str__ = str.__str__


XAmzTargetDescribeLogStreamsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLogStreams | str, open_enum_validator(XAmzTargetDescribeLogStreams)
]
