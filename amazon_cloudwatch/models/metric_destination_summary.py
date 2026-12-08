from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricDestinationSummary(SdkBaseModel):
    destination: Optional[str] = Field(default=UNSET, alias="Destination")
    """Specifies whether the destination is CloudWatch or Evidently."""

    destination_arn: Optional[str] = Field(default=UNSET, alias="DestinationArn")
    """If the destination is Evidently, this specifies the ARN of the Evidently experiment that receives the metrics."""

    iam_role_arn: Optional[str] = Field(default=UNSET, alias="IamRoleArn")
    """This field appears only when the destination is Evidently. It specifies the ARN of the IAM role that is used to
    write to the Evidently experiment that receives the metrics."""


class MetricDestinationSummaryDict(TypedDict):
    destination: NotRequired[str]
    destination_arn: NotRequired[str]
    iam_role_arn: NotRequired[str]
