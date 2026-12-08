from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeMetricFilters(str, Enum):
    LOGS_20140328_DESCRIBE_METRIC_FILTERS = "Logs_20140328.DescribeMetricFilters"

    __str__ = str.__str__


XAmzTargetDescribeMetricFiltersOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeMetricFilters | str, open_enum_validator(XAmzTargetDescribeMetricFilters)
]
