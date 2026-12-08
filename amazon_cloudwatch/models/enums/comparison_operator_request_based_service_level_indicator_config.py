from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonOperatorRequestBasedServiceLevelIndicatorConfig(str, Enum):
    """The arithmetic operation to use when comparing the specified metric to the threshold. This parameter is required
    if this SLO is tracking the Latency metric."""

    GREATER_THAN_OR_EQUAL_TO = "GreaterThanOrEqualTo"
    GREATER_THAN = "GreaterThan"
    LESS_THAN = "LessThan"
    LESS_THAN_OR_EQUAL_TO = "LessThanOrEqualTo"

    __str__ = str.__str__


ComparisonOperatorRequestBasedServiceLevelIndicatorConfigOrStr: TypeAlias = Annotated[
    ComparisonOperatorRequestBasedServiceLevelIndicatorConfig | str,
    open_enum_validator(ComparisonOperatorRequestBasedServiceLevelIndicatorConfig),
]
