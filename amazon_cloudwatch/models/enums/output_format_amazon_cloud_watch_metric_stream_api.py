from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputFormatAmazonCloudWatchMetricStreamApi(str, Enum):
    """The output format for the stream. Valid values are json, opentelemetry1.0, and opentelemetry0.7. For more
    information about metric stream output formats, see Metric streams output formats."""

    JSON = "json"
    OPENTELEMETRY0_7 = "opentelemetry0.7"
    OPENTELEMETRY1_0 = "opentelemetry1.0"

    __str__ = str.__str__


OutputFormatAmazonCloudWatchMetricStreamApiOrStr: TypeAlias = Annotated[
    OutputFormatAmazonCloudWatchMetricStreamApi | str, open_enum_validator(OutputFormatAmazonCloudWatchMetricStreamApi)
]
