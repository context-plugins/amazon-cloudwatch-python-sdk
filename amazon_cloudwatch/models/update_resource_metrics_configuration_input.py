from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_metric_selection import ResourceMetricSelection, ResourceMetricSelectionDict


class UpdateResourceMetricsConfigurationInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services resource to update the resource metrics configuration
    for."""

    metric_selections: Optional[list[ResourceMetricSelection]] = Field(default=UNSET, alias="MetricSelections")
    """Specifies which metrics Amazon CloudWatch collects for the resource. The selections that you provide completely
    replace any existing metric selections. If you omit this parameter, Amazon CloudWatch removes any existing metric
    selection filter and collects all available detailed metrics for the resource."""


class UpdateResourceMetricsConfigurationInputDict(TypedDict):
    resource_arn: str
    metric_selections: NotRequired[list[ResourceMetricSelectionDict]]
