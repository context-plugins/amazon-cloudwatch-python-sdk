from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .insight_rule_contributor import InsightRuleContributor, InsightRuleContributorDict
from .insight_rule_metric_datapoint import InsightRuleMetricDatapoint, InsightRuleMetricDatapointDict


class GetInsightRuleReportOutput(SdkBaseModel):
    key_labels: Optional[list[str]] = Field(default=UNSET, alias="KeyLabels")
    """An array of the strings used as the keys for this rule. The keys are the dimensions used to classify
    contributors. If the rule contains more than one key, then each unique combination of values for the keys is counted
    as a unique contributor."""

    aggregation_statistic: Optional[str] = Field(default=UNSET, alias="AggregationStatistic")
    """Specifies whether this rule aggregates contributor data by COUNT or SUM."""

    aggregate_value: Optional[float] = Field(default=UNSET, alias="AggregateValue")
    """The sum of the values from all individual contributors that match the rule."""

    approximate_unique_count: Optional[int] = Field(default=UNSET, alias="ApproximateUniqueCount")
    """An approximate count of the unique contributors found by this rule in this time period."""

    contributors: Optional[list[InsightRuleContributor]] = Field(default=UNSET, alias="Contributors")
    """An array of the unique contributors found by this rule in this time period. If the rule contains multiple keys,
    each combination of values for the keys counts as a unique contributor."""

    metric_datapoints: Optional[list[InsightRuleMetricDatapoint]] = Field(default=UNSET, alias="MetricDatapoints")
    """A time series of metric data points that matches the time period in the rule request."""


class GetInsightRuleReportOutputDict(TypedDict):
    key_labels: NotRequired[list[str]]
    aggregation_statistic: NotRequired[str]
    aggregate_value: NotRequired[float]
    approximate_unique_count: NotRequired[int]
    contributors: NotRequired[list[InsightRuleContributorDict]]
    metric_datapoints: NotRequired[list[InsightRuleMetricDatapointDict]]
