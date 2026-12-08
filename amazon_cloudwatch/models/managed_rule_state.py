from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ManagedRuleState(SdkBaseModel):
    rule_name: str = Field(alias="RuleName")
    """The name of the Contributor Insights rule that contains data for the specified Amazon Web Services resource."""

    state: str = Field(alias="State")
    """Indicates whether the rule is enabled or disabled."""


class ManagedRuleStateDict(TypedDict):
    rule_name: str
    state: str
