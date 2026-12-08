from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_filter import MetricFilter, MetricFilterDict


class DescribeMetricFiltersResponse(SdkBaseModel):
    metric_filters: Optional[list[MetricFilter]] = Field(default=UNSET, alias="metricFilters")
    """The metric filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeMetricFiltersResponseDict(TypedDict):
    metric_filters: NotRequired[list[MetricFilterDict]]
    next_token: NotRequired[str]
