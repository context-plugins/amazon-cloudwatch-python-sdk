from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnableInsightRulesInput(SdkBaseModel):
    rule_names: list[str] = Field(alias="RuleNames")
    """An array of the rule names to enable. If you need to find out the names of your rules, use
    DescribeInsightRules."""


class EnableInsightRulesInputDict(TypedDict):
    rule_names: list[str]
