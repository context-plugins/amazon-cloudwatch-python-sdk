from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dimension import Dimension, DimensionDict


class MetricReference(SdkBaseModel):
    namespace: str = Field(alias="Namespace")
    """The namespace of the metric. For more information, see CloudWatchNamespaces."""

    metric_type: str = Field(alias="MetricType")
    """Used to display the appropriate statistics in the CloudWatch console."""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """An array of one or more dimensions that further define the metric. For more information, see
    CloudWatchDimensions."""

    metric_name: str = Field(alias="MetricName")
    """The name of the metric."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """Amazon Web Services account ID."""


class MetricReferenceDict(TypedDict):
    namespace: str
    metric_type: str
    dimensions: NotRequired[list[DimensionDict]]
    metric_name: str
    account_id: NotRequired[str]
