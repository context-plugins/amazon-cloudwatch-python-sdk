from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_rule_description import ManagedRuleDescription, ManagedRuleDescriptionDict


class ListManagedInsightRulesOutput(SdkBaseModel):
    managed_rules: Optional[list[ManagedRuleDescription]] = Field(default=UNSET, alias="ManagedRules")
    """The managed rules that are available for the specified Amazon Web Services resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Include this value to get the next set of rules if the value was returned by the previous operation."""


class ListManagedInsightRulesOutputDict(TypedDict):
    managed_rules: NotRequired[list[ManagedRuleDescriptionDict]]
    next_token: NotRequired[str]
