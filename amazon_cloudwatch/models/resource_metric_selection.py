from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceMetricSelection(SdkBaseModel):
    include_metrics: list[str] = Field(alias="IncludeMetrics")
    """The names of the metrics to collect for the resource. Amazon CloudWatch collects only the metrics that you list
    here."""


class ResourceMetricSelectionDict(TypedDict):
    include_metrics: list[str]
