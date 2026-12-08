from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_signals_metric_data_query import (
    ApplicationSignalsMetricDataQuery,
    ApplicationSignalsMetricDataQueryDict,
)


class MonitoredRequestCountMetricDataQueries(SdkBaseModel):
    """Exactly one member is set."""

    good_count_metric: Optional[list[ApplicationSignalsMetricDataQuery]] = Field(default=UNSET, alias="GoodCountMetric")
    """If you want to count "good requests" to determine the percentage of successful requests for this request-based
    SLO, specify the metric to use as "good requests" in this structure."""

    bad_count_metric: Optional[list[ApplicationSignalsMetricDataQuery]] = Field(default=UNSET, alias="BadCountMetric")
    """If you want to count "bad requests" to determine the percentage of successful requests for this request-based
    SLO, specify the metric to use as "bad requests" in this structure."""


class MonitoredRequestCountMetricDataQueriesDict(TypedDict):
    good_count_metric: NotRequired[list[ApplicationSignalsMetricDataQueryDict]]
    bad_count_metric: NotRequired[list[ApplicationSignalsMetricDataQueryDict]]
