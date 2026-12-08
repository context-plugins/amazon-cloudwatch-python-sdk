from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_signals_metric_data_query import (
    ApplicationSignalsMetricDataQuery,
    ApplicationSignalsMetricDataQueryDict,
)


class MetricGraph(SdkBaseModel):
    metric_data_queries: Optional[list[ApplicationSignalsMetricDataQuery]] = Field(
        default=UNSET, alias="MetricDataQueries"
    )
    """An array of metric data queries that define the metrics to be retrieved and analyzed as part of the audit finding
    context."""

    start_time: Optional[str] = Field(default=UNSET, alias="StartTime")
    """The start time for the metric data included in this graph. When used in a raw HTTP Query API, it is formatted as
    epoch time in seconds."""

    end_time: Optional[str] = Field(default=UNSET, alias="EndTime")
    """The end time for the metric data included in this graph. When used in a raw HTTP Query API, it is formatted as
    epoch time in seconds."""


class MetricGraphDict(TypedDict):
    metric_data_queries: NotRequired[list[ApplicationSignalsMetricDataQueryDict]]
    start_time: NotRequired[str]
    end_time: NotRequired[str]
