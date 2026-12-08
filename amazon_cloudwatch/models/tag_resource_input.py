from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The ARN of the CloudWatch resource that you're adding tags to. The ARN format of an alarm is
    arn:aws:cloudwatch:Region:account-id:alarm:alarm-name The ARN format of a Contributor Insights rule is
    arn:aws:cloudwatch:Region:account-id:insight-rule/insight-rule-name The ARN format of a dashboard is
    arn:aws:cloudwatch::account-id:dashboard/dashboard-name The ARN format of a metric stream is
    arn:aws:cloudwatch:Region:account-id:metric-stream/metric-stream-name For more information about ARN format, see
    Resource Types Defined by Amazon CloudWatch in the Amazon Web Services General Reference."""

    tags: list[TagModel] = Field(alias="Tags")
    """The list of key-value pairs to associate with the alarm."""


class TagResourceInputDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
