from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The ARN of the CloudWatch resource that you want to view tags for. The ARN format of an alarm is
    arn:aws:cloudwatch:Region:account-id:alarm:alarm-name The ARN format of a Contributor Insights rule is
    arn:aws:cloudwatch:Region:account-id:insight-rule/insight-rule-name The ARN format of a dashboard is
    arn:aws:cloudwatch::account-id:dashboard/dashboard-name The ARN format of a metric stream is
    arn:aws:cloudwatch:Region:account-id:metric-stream/metric-stream-name For more information about ARN format, see
    Resource Types Defined by Amazon CloudWatch in the Amazon Web Services General Reference."""


class ListTagsForResourceInputDict(TypedDict):
    resource_arn: str
