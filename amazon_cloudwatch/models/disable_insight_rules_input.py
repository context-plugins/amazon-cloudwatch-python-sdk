from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisableInsightRulesInput(SdkBaseModel):
    rule_names: list[str] = Field(alias="RuleNames")
    """An array of the rule names to disable. If you need to find out the names of your rules, use
    DescribeInsightRules."""


class DisableInsightRulesInputDict(TypedDict):
    rule_names: list[str]
