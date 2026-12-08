from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonOperatorServiceLevelIndicatorConfig(str, Enum):
    """The arithmetic operation to use when comparing the specified metric to the threshold. This is not required if
    CreateRecommendedSlo is set to true."""

    GREATER_THAN_OR_EQUAL_TO = "GreaterThanOrEqualTo"
    GREATER_THAN = "GreaterThan"
    LESS_THAN = "LessThan"
    LESS_THAN_OR_EQUAL_TO = "LessThanOrEqualTo"

    __str__ = str.__str__


ComparisonOperatorServiceLevelIndicatorConfigOrStr: TypeAlias = Annotated[
    ComparisonOperatorServiceLevelIndicatorConfig | str,
    open_enum_validator(ComparisonOperatorServiceLevelIndicatorConfig),
]
