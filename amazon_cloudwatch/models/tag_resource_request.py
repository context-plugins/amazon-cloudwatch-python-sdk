from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the CloudWatch resource that you want to set tags for. The ARN format of an
    Application Signals SLO is arn:aws:cloudwatch:Region:account-id:slo:slo-name For more information about ARN format,
    see Resource Types Defined by Amazon CloudWatch in the Amazon Web Services General Reference."""

    tags: list[TagModel] = Field(alias="Tags")
    """The list of key-value pairs to associate with the alarm."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
