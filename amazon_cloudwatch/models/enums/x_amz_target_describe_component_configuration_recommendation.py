from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeComponentConfigurationRecommendation(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_COMPONENT_CONFIGURATION_RECOMMENDATION = "EC2WindowsBarleyService.DescribeComponentConfigurationRecommendation"

    __str__ = str.__str__


XAmzTargetDescribeComponentConfigurationRecommendationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeComponentConfigurationRecommendation | str,
    open_enum_validator(XAmzTargetDescribeComponentConfigurationRecommendation),
]
