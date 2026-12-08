from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ManagedRule(SdkBaseModel):
    template_name: str = Field(alias="TemplateName")
    """The template name for the managed Contributor Insights rule, as returned by ListManagedInsightRules."""

    resource_arn: str = Field(alias="ResourceARN")
    """The ARN of an Amazon Web Services resource that has managed Contributor Insights rules."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs that you can associate with a managed Contributor Insights rule. You can associate as
    many as 50 tags with a rule. Tags can help you organize and categorize your resources. You also can use them to
    scope user permissions by granting a user permission to access or change only the resources that have certain tag
    values. To associate tags with a rule, you must have the cloudwatch:TagResource permission in addition to the
    cloudwatch:PutInsightRule permission. If you are using this operation to update an existing Contributor Insights
    rule, any tags that you specify in this"""


class ManagedRuleDict(TypedDict):
    template_name: str
    resource_arn: str
    tags: NotRequired[list[TagModelDict]]
