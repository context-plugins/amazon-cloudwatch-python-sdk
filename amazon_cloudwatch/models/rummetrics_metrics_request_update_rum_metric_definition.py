from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_definition_request import MetricDefinitionRequest, MetricDefinitionRequestDict


class RummetricsMetricsRequestUpdateRumMetricDefinition(SdkBaseModel):
    destination: str = Field(alias="Destination")
    """The destination to send the metrics to. Valid values are CloudWatch and Evidently. If you specify Evidently, you
    must also specify the ARN of the CloudWatchEvidently experiment that will receive the metrics and an IAM role that
    has permission to write to the experiment."""

    destination_arn: Optional[str] = Field(default=UNSET, alias="DestinationArn")
    """This parameter is required if Destination is Evidently. If Destination is CloudWatch, do not use this parameter.
    This parameter specifies the ARN of the Evidently experiment that is to receive the metrics. You must have already
    defined this experiment as a valid destination. For more information, see PutRumMetricsDestination."""

    metric_definition: MetricDefinitionRequest = Field(alias="MetricDefinition")
    metric_definition_id: str = Field(alias="MetricDefinitionId")
    """The ID of the metric definition to update."""


class RummetricsMetricsRequestUpdateRumMetricDefinitionDict(TypedDict):
    destination: str
    destination_arn: NotRequired[str]
    metric_definition: MetricDefinitionRequestDict
    metric_definition_id: str
