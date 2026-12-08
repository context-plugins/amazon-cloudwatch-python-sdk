from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnitAmazonCloudWatchOperationsApi(str, Enum):
    """If you omit Unit then all data that was collected with any unit is returned, along with the corresponding units
    that were specified when the data was reported to CloudWatch. If you specify a unit, the operation returns only data
    that was collected with that unit specified. If you specify a unit that does not match the data collected, the
    results of the operation are null. CloudWatch does not perform unit conversions."""

    MICROSECONDS = "Microseconds"
    MILLISECONDS = "Milliseconds"
    SECONDS = "Seconds"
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


UnitAmazonCloudWatchOperationsApiOrStr: TypeAlias = Annotated[
    UnitAmazonCloudWatchOperationsApi | str, open_enum_validator(UnitAmazonCloudWatchOperationsApi)
]
