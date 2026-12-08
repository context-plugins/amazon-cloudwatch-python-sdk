from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_rule_state import ManagedRuleState, ManagedRuleStateDict


class ManagedRuleDescription(SdkBaseModel):
    template_name: Optional[str] = Field(default=UNSET, alias="TemplateName")
    """The template name for the managed rule. Used to enable managed rules using PutManagedInsightRules."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceARN")
    """If a managed rule is enabled, this is the ARN for the related Amazon Web Services resource."""

    rule_state: Optional[ManagedRuleState] = Field(default=UNSET, alias="RuleState")


class ManagedRuleDescriptionDict(TypedDict):
    template_name: NotRequired[str]
    resource_arn: NotRequired[str]
    rule_state: NotRequired[ManagedRuleStateDict]
