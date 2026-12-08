from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dimension import Dimension, DimensionDict


class ApplicationSignalsMetric(SdkBaseModel):
    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The namespace of the metric. For more information, see Namespaces."""

    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """The name of the metric to use."""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """An array of one or more dimensions to use to define the metric that you want to use. For more information, see
    Dimensions."""


class ApplicationSignalsMetricDict(TypedDict):
    namespace: NotRequired[str]
    metric_name: NotRequired[str]
    dimensions: NotRequired[list[DimensionDict]]
