from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnitPutMetricAlarmInput(str, Enum):
    """The unit of measure for the statistic. For example, the units for the Amazon EC2 NetworkIn metric are Bytes
    because NetworkIn tracks the number of bytes that an instance receives on all network interfaces. You can also
    specify a unit when you create a custom metric. Units help provide conceptual meaning to your data. Metric data
    points that specify a unit of measure, such as Percent, are aggregated separately. If you are creating an alarm
    based on a metric math expression, you can specify the unit for each metric (if needed) within the objects in the
    Metrics array. If you don't specify Unit, C"""

    SECONDS = "Seconds"
    MICROSECONDS = "Microseconds"
    MILLISECONDS = "Milliseconds"
    BYTES = "Bytes"
    KILOBYTES = "Kilobytes"
    MEGABYTES = "Megabytes"
    GIGABYTES = "Gigabytes"
    TERABYTES = "Terabytes"
    BITS = "Bits"
    KILOBITS = "Kilobits"
    MEGABITS = "Megabits"
    GIGABITS = "Gigabits"
    TERABITS = "Terabits"
    PERCENT = "Percent"
    COUNT = "Count"
    BYTES_SECOND = "Bytes/Second"
    KILOBYTES_SECOND = "Kilobytes/Second"
    MEGABYTES_SECOND = "Megabytes/Second"
    GIGABYTES_SECOND = "Gigabytes/Second"
    TERABYTES_SECOND = "Terabytes/Second"
    BITS_SECOND = "Bits/Second"
    KILOBITS_SECOND = "Kilobits/Second"
    MEGABITS_SECOND = "Megabits/Second"
    GIGABITS_SECOND = "Gigabits/Second"
    TERABITS_SECOND = "Terabits/Second"
    COUNT_SECOND = "Count/Second"
    NONE = "None"

    __str__ = str.__str__


UnitPutMetricAlarmInputOrStr: TypeAlias = Annotated[
    UnitPutMetricAlarmInput | str, open_enum_validator(UnitPutMetricAlarmInput)
]
