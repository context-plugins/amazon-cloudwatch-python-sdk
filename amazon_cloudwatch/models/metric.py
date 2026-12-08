from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dimension import Dimension, DimensionDict


class Metric(SdkBaseModel):
    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The namespace of the metric."""

    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """The name of the metric. This is a required field."""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """The dimensions for the metric."""


class MetricDict(TypedDict):
    namespace: NotRequired[str]
    metric_name: NotRequired[str]
    dimensions: NotRequired[list[DimensionDict]]
