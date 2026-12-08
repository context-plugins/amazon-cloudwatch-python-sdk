from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .insight_rule_contributor_datapoint import InsightRuleContributorDatapoint, InsightRuleContributorDatapointDict


class InsightRuleContributor(SdkBaseModel):
    keys: list[str] = Field(alias="Keys")
    """One of the log entry field keywords that is used to define contributors for this rule."""

    approximate_aggregate_value: float = Field(alias="ApproximateAggregateValue")
    """An approximation of the aggregate value that comes from this contributor."""

    datapoints: list[InsightRuleContributorDatapoint] = Field(alias="Datapoints")
    """An array of the data points where this contributor is present. Only the data points when this contributor
    appeared are included in the array."""


class InsightRuleContributorDict(TypedDict):
    keys: list[str]
    approximate_aggregate_value: float
    datapoints: list[InsightRuleContributorDatapointDict]
