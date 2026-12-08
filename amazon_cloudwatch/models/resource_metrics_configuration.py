from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .resource_metric_selection import ResourceMetricSelection, ResourceMetricSelectionDict


class ResourceMetricsConfiguration(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services resource that this configuration applies to."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The date and time that the resource metrics configuration was created."""

    updated_at: RFC3339DateTime = Field(alias="UpdatedAt")
    """The date and time that the resource metrics configuration was last updated. When the configuration is first
    created, this value is the same as CreatedAt."""

    metric_selections: Optional[list[ResourceMetricSelection]] = Field(default=UNSET, alias="MetricSelections")
    """The metrics that Amazon CloudWatch collects for the resource. If this field is not present, Amazon CloudWatch
    collects all available detailed metrics for the resource."""


class ResourceMetricsConfigurationDict(TypedDict):
    resource_arn: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    metric_selections: NotRequired[list[ResourceMetricSelectionDict]]
