from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetInsightRuleReportInput(SdkBaseModel):
    rule_name: str = Field(alias="RuleName")
    """The name of the rule that you want to see data from."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The start time of the data to use in the report. When used in a raw HTTP Query API, it is formatted as
    yyyy-MM-dd'T'HH:mm:ss. For example, 2019-07-01T23:59:59."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The end time of the data to use in the report. When used in a raw HTTP Query API, it is formatted as
    yyyy-MM-dd'T'HH:mm:ss. For example, 2019-07-01T23:59:59."""

    period: int = Field(alias="Period")
    """The period, in seconds, to use for the statistics in the InsightRuleMetricDatapoint results."""

    max_contributor_count: Optional[int] = Field(default=UNSET, alias="MaxContributorCount")
    """The maximum number of contributors to include in the report. The range is 1 to 100. If you omit this, the default
    of 10 is used."""

    metrics: Optional[list[str]] = Field(default=UNSET, alias="Metrics")
    """Specifies which metrics to use for aggregation of contributor values for the report. You can specify one or more
    of the following metrics: UniqueContributors -- the number of unique contributors for each data point.
    MaxContributorValue -- the value of the top contributor for each data point. The identity of the contributor might
    change for each data point in the graph. If this rule aggregates by COUNT, the top contributor for each data point
    is the contributor with the most occurrences in that period. If the rule aggregates by SUM, the top contributor is
    the contributor with the highest sum in"""

    order_by: Optional[str] = Field(default=UNSET, alias="OrderBy")
    """Determines what statistic to use to rank the contributors. Valid values are Sum and Maximum."""


class GetInsightRuleReportInputDict(TypedDict):
    rule_name: str
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    period: int
    max_contributor_count: NotRequired[int]
    metrics: NotRequired[list[str]]
    order_by: NotRequired[str]
