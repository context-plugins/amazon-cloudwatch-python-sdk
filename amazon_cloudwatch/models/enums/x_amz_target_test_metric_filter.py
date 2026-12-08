from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTestMetricFilter(str, Enum):
    LOGS_20140328_TEST_METRIC_FILTER = "Logs_20140328.TestMetricFilter"

    __str__ = str.__str__


XAmzTargetTestMetricFilterOrStr: TypeAlias = Annotated[
    XAmzTargetTestMetricFilter | str, open_enum_validator(XAmzTargetTestMetricFilter)
]
