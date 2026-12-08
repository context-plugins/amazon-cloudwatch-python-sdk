from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RummetricsMetricsdestinationRequest(SdkBaseModel):
    destination: str = Field(alias="Destination")
    """Defines the destination to send the metrics to. Valid values are CloudWatch and Evidently. If you specify
    Evidently, you must also specify the ARN of the CloudWatchEvidently experiment that is to be the destination and an
    IAM role that has permission to write to the experiment."""

    destination_arn: Optional[str] = Field(default=UNSET, alias="DestinationArn")
    """Use this parameter only if Destination is Evidently. This parameter specifies the ARN of the Evidently experiment
    that will receive the extended metrics."""

    iam_role_arn: Optional[str] = Field(default=UNSET, alias="IamRoleArn")
    """This parameter is required if Destination is Evidently. If Destination is CloudWatch, don't use this parameter.
    This parameter specifies the ARN of an IAM role that RUM will assume to write to the Evidently experiment that you
    are sending metrics to. This role must have permission to write to that experiment. If you specify this parameter,
    you must be signed on to a role that has PassRole permissions attached to it, to allow the role to be passed. The
    CloudWatchAmazonCloudWatchRUMFullAccess policy doesn't include PassRole permissions."""


class RummetricsMetricsdestinationRequestDict(TypedDict):
    destination: str
    destination_arn: NotRequired[str]
    iam_role_arn: NotRequired[str]
