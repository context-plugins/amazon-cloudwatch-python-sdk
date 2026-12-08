from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .managed_rule import ManagedRule, ManagedRuleDict


class PutManagedInsightRulesInput(SdkBaseModel):
    managed_rules: list[ManagedRule] = Field(alias="ManagedRules")
    """A list of ManagedRules to enable."""


class PutManagedInsightRulesInputDict(TypedDict):
    managed_rules: list[ManagedRuleDict]
