from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.scan_by_get_metric_data_input import ScanByGetMetricDataInputOrStr
from .label_options import LabelOptions, LabelOptionsDict
from .metric_data_query import MetricDataQuery, MetricDataQueryDict


class GetMetricDataInput(SdkBaseModel):
    metric_data_queries: list[MetricDataQuery] = Field(alias="MetricDataQueries")
    """The metric queries to be returned. A single GetMetricData call can include as many as 500 MetricDataQuery
    structures. Each of these structures can specify either a metric to retrieve, a Metrics Insights query, or a math
    expression to perform on retrieved data."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The time stamp indicating the earliest data to be returned. The value specified is inclusive; results include
    data points with the specified time stamp. CloudWatch rounds the specified time stamp as follows: Start time less
    than 15 days ago - Round down to the nearest whole minute. For example, 12:32:34 is rounded down to 12:32:00. Start
    time between 15 and 63 days ago - Round down to the nearest 5-minute clock interval. For example, 12:32:34 is
    rounded down to 12:30:00. Start time greater than 63 days ago - Round down to the nearest 1-hour clock interval. For
    example, 12:32:34 is rounded down"""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The time stamp indicating the latest data to be returned. The value specified is exclusive; results include data
    points up to the specified time stamp. For better performance, specify StartTime and EndTime values that align with
    the value of the metric's Period and sync up with the beginning and end of an hour. For example, if the Period of a
    metric is 5 minutes, specifying 12:05 or 12:30 as EndTime can get a faster response from CloudWatch than setting
    12:07 or 12:29 as the EndTime."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Include this value, if it was returned by the previous GetMetricData operation, to get the next set of data
    points."""

    scan_by: Optional[ScanByGetMetricDataInputOrStr] = Field(default=UNSET, alias="ScanBy")
    """The order in which data points should be returned. TimestampDescending returns the newest data first and
    paginates when the MaxDatapoints limit is reached. TimestampAscending returns the oldest data first and paginates
    when the MaxDatapoints limit is reached. If you omit this parameter, the default of TimestampDescending is used."""

    max_datapoints: Optional[int] = Field(default=UNSET, alias="MaxDatapoints")
    """The maximum number of data points the request should return before paginating. If you omit this, the default of
    100,800 is used."""

    label_options: Optional[LabelOptions] = Field(default=UNSET, alias="LabelOptions")


class GetMetricDataInputDict(TypedDict):
    metric_data_queries: list[MetricDataQueryDict]
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    next_token: NotRequired[str]
    scan_by: NotRequired[ScanByGetMetricDataInputOrStr]
    max_datapoints: NotRequired[int]
    label_options: NotRequired[LabelOptionsDict]
