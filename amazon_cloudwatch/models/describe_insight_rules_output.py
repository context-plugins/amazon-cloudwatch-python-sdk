from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .insight_rule import InsightRule, InsightRuleDict


class DescribeInsightRulesOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If this parameter is present, it is a token that marks the start of the next batch of returned results."""

    insight_rules: Optional[list[InsightRule]] = Field(default=UNSET, alias="InsightRules")
    """The rules returned by the operation."""


class DescribeInsightRulesOutputDict(TypedDict):
    next_token: NotRequired[str]
    insight_rules: NotRequired[list[InsightRuleDict]]
