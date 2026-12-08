from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonOperatorAmazonCloudWatchOperationsApi(str, Enum):
    """The arithmetic operation used when comparing the specified metric to the threshold."""

    GREATER_THAN_OR_EQUAL_TO = "GreaterThanOrEqualTo"
    GREATER_THAN = "GreaterThan"
    LESS_THAN = "LessThan"
    LESS_THAN_OR_EQUAL_TO = "LessThanOrEqualTo"

    __str__ = str.__str__


ComparisonOperatorAmazonCloudWatchOperationsApiOrStr: TypeAlias = Annotated[
    ComparisonOperatorAmazonCloudWatchOperationsApi | str,
    open_enum_validator(ComparisonOperatorAmazonCloudWatchOperationsApi),
]
