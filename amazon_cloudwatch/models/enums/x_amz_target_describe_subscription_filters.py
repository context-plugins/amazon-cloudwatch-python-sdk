from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeSubscriptionFilters(str, Enum):
    LOGS_20140328_DESCRIBE_SUBSCRIPTION_FILTERS = "Logs_20140328.DescribeSubscriptionFilters"

    __str__ = str.__str__


XAmzTargetDescribeSubscriptionFiltersOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeSubscriptionFilters | str, open_enum_validator(XAmzTargetDescribeSubscriptionFilters)
]
