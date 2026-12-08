from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanByGetMetricDataInput(str, Enum):
    """The order in which data points should be returned. TimestampDescending returns the newest data first and
    paginates when the MaxDatapoints limit is reached. TimestampAscending returns the oldest data first and paginates
    when the MaxDatapoints limit is reached. If you omit this parameter, the default of TimestampDescending is used."""

    TIMESTAMP_DESCENDING = "TimestampDescending"
    TIMESTAMP_ASCENDING = "TimestampAscending"

    __str__ = str.__str__


ScanByGetMetricDataInputOrStr: TypeAlias = Annotated[
    ScanByGetMetricDataInput | str, open_enum_validator(ScanByGetMetricDataInput)
]
