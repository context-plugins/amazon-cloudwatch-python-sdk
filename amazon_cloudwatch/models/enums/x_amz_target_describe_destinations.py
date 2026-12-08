from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDestinations(str, Enum):
    LOGS_20140328_DESCRIBE_DESTINATIONS = "Logs_20140328.DescribeDestinations"

    __str__ = str.__str__


XAmzTargetDescribeDestinationsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDestinations | str, open_enum_validator(XAmzTargetDescribeDestinations)
]
