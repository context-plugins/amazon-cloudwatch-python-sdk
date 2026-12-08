from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MetricStreamStatisticsMetric(SdkBaseModel):
    namespace: str = Field(alias="Namespace")
    """The namespace of the metric."""

    metric_name: str = Field(alias="MetricName")
    """The name of the metric."""


class MetricStreamStatisticsMetricDict(TypedDict):
    namespace: str
    metric_name: str
