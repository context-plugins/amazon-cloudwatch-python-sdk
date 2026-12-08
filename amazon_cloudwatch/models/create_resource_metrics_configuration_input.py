from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_metric_selection import ResourceMetricSelection, ResourceMetricSelectionDict


class CreateResourceMetricsConfigurationInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services resource to enable detailed monitoring for."""

    metric_selections: Optional[list[ResourceMetricSelection]] = Field(default=UNSET, alias="MetricSelections")
    """Specifies which metrics Amazon CloudWatch collects for the resource. If you omit this parameter, Amazon
    CloudWatch collects all available detailed metrics for the resource."""


class CreateResourceMetricsConfigurationInputDict(TypedDict):
    resource_arn: str
    metric_selections: NotRequired[list[ResourceMetricSelectionDict]]
