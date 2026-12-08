from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeObservation(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_OBSERVATION = "EC2WindowsBarleyService.DescribeObservation"

    __str__ = str.__str__


XAmzTargetDescribeObservationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeObservation | str, open_enum_validator(XAmzTargetDescribeObservation)
]
