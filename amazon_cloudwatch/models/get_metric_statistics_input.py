from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dimension import Dimension, DimensionDict
from .enums.statistic_amazon_cloud_watch_amazon_cloudwatch_api_api import (
    StatisticAmazonCloudWatchAmazonCloudwatchApiApiOrStr,
)
from .enums.unit_get_metric_statistics_input import UnitGetMetricStatisticsInputOrStr


class GetMetricStatisticsInput(SdkBaseModel):
    namespace: str = Field(alias="Namespace")
    """The namespace of the metric, with or without spaces."""

    metric_name: str = Field(alias="MetricName")
    """The name of the metric, with or without spaces."""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """The dimensions. If the metric contains multiple dimensions, you must include a value for each dimension.
    CloudWatch treats each unique combination of dimensions as a separate metric. If a specific combination of
    dimensions was not published, you can't retrieve statistics for it. You must specify the same dimensions that were
    used when the metrics were created. For an example, see Dimension Combinations in the Amazon CloudWatch User Guide.
    For more information about specifying dimensions, see Publishing Metrics in the Amazon CloudWatch User Guide."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The time stamp that determines the first data point to return. Start times are evaluated relative to the time
    that CloudWatch receives the request. The value specified is inclusive; results include data points with the
    specified time stamp. In a raw HTTP query, the time stamp must be in ISO 8601 UTC format (for example,
    2016-10-03T23:00:00Z). CloudWatch rounds the specified time stamp as follows: Start time less than 15 days ago -
    Round down to the nearest whole minute. For example, 12:32:34 is rounded down to 12:32:00. Start time between 15 and
    63 days ago - Round down to the nearest 5-minute"""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The time stamp that determines the last data point to return. The value specified is exclusive; results include
    data points up to the specified time stamp. In a raw HTTP query, the time stamp must be in ISO 8601 UTC format (for
    example, 2016-10-10T23:00:00Z)."""

    period: int = Field(alias="Period")
    """The granularity, in seconds, of the returned data points. For metrics with regular resolution, a period can be as
    short as one minute (60 seconds) and must be a multiple of 60. For high-resolution metrics that are collected at
    intervals of less than one minute, the period can be 1, 5, 10, 20, 30, 60, or any multiple of 60. High-resolution
    metrics are those metrics stored by a PutMetricData call that includes a StorageResolution of 1 second. If the
    StartTime parameter specifies a time stamp that is greater than 3 hours ago, you must specify the period as follows
    or no data points in that time r"""

    statistics: Optional[list[StatisticAmazonCloudWatchAmazonCloudwatchApiApiOrStr]] = Field(
        default=UNSET, alias="Statistics"
    )
    """The metric statistics, other than percentile. For percentile statistics, use ExtendedStatistics. When calling
    GetMetricStatistics, you must specify either Statistics or ExtendedStatistics, but not both."""

    extended_statistics: Optional[list[str]] = Field(default=UNSET, alias="ExtendedStatistics")
    """The percentile statistics. Specify values between p0.0 and p100. When calling GetMetricStatistics, you must
    specify either Statistics or ExtendedStatistics, but not both. Percentile statistics are not available for metrics
    when any of the metric values are negative numbers."""

    unit: Optional[UnitGetMetricStatisticsInputOrStr] = Field(default=UNSET, alias="Unit")
    """The unit for a given metric. If you omit Unit, all data that was collected with any unit is returned, along with
    the corresponding units that were specified when the data was reported to CloudWatch. If you specify a unit, the
    operation returns only data that was collected with that unit specified. If you specify a unit that does not match
    the data collected, the results of the operation are null. CloudWatch does not perform unit conversions."""


class GetMetricStatisticsInputDict(TypedDict):
    namespace: str
    metric_name: str
    dimensions: NotRequired[list[DimensionDict]]
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    period: int
    statistics: NotRequired[list[StatisticAmazonCloudWatchAmazonCloudwatchApiApiOrStr]]
    extended_statistics: NotRequired[list[str]]
    unit: NotRequired[UnitGetMetricStatisticsInputOrStr]
