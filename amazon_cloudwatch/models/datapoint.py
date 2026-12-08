from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.unit_amazon_cloud_watch_amazon_cloudwatch_api_api import UnitAmazonCloudWatchAmazonCloudwatchApiApiOrStr


class Datapoint(SdkBaseModel):
    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The time stamp used for the data point."""

    sample_count: Optional[float] = Field(default=UNSET, alias="SampleCount")
    """The number of metric values that contributed to the aggregate value of this data point."""

    average: Optional[float] = Field(default=UNSET, alias="Average")
    """The average of the metric values that correspond to the data point."""

    sum: Optional[float] = Field(default=UNSET, alias="Sum")
    """The sum of the metric values for the data point."""

    minimum: Optional[float] = Field(default=UNSET, alias="Minimum")
    """The minimum metric value for the data point."""

    maximum: Optional[float] = Field(default=UNSET, alias="Maximum")
    """The maximum metric value for the data point."""

    unit: Optional[UnitAmazonCloudWatchAmazonCloudwatchApiApiOrStr] = Field(default=UNSET, alias="Unit")
    """The standard unit for the data point."""

    extended_statistics: Optional[dict[str, float]] = Field(default=UNSET, alias="ExtendedStatistics")
    """The percentile statistic for the data point."""


class DatapointDict(TypedDict):
    timestamp: NotRequired[RFC3339DateTime]
    sample_count: NotRequired[float]
    average: NotRequired[float]
    sum: NotRequired[float]
    minimum: NotRequired[float]
    maximum: NotRequired[float]
    unit: NotRequired[UnitAmazonCloudWatchAmazonCloudwatchApiApiOrStr]
    extended_statistics: NotRequired[dict[str, float]]
