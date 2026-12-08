from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeComponentConfiguration(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_COMPONENT_CONFIGURATION = "EC2WindowsBarleyService.DescribeComponentConfiguration"

    __str__ = str.__str__


XAmzTargetDescribeComponentConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeComponentConfiguration | str, open_enum_validator(XAmzTargetDescribeComponentConfiguration)
]
