from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OTelEnrichmentMetricSelector(SdkBaseModel):
    namespace: str = Field(alias="Namespace")
    """The namespace of the metrics to select. Namespaces are matched exactly and are case-sensitive."""

    metric_names: Optional[list[str]] = Field(default=UNSET, alias="MetricNames")
    """The names of the metrics to select within the namespace. Metric names are matched exactly and are case-sensitive.
    If this parameter is omitted, every metric in the namespace is selected. A maximum of 100 metric names is allowed
    for each selector."""


class OTelEnrichmentMetricSelectorDict(TypedDict):
    namespace: str
    metric_names: NotRequired[list[str]]
