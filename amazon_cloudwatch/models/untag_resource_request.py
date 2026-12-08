from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the CloudWatch resource that you want to delete tags from. The ARN format of an
    Application Signals SLO is arn:aws:cloudwatch:Region:account-id:slo:slo-name For more information about ARN format,
    see Resource Types Defined by Amazon CloudWatch in the Amazon Web Services General Reference."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """The list of tag keys to remove from the resource."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
