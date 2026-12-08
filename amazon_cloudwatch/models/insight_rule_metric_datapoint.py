from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class InsightRuleMetricDatapoint(SdkBaseModel):
    timestamp: RFC3339DateTime = Field(alias="Timestamp")
    """The timestamp of the data point."""

    unique_contributors: Optional[float] = Field(default=UNSET, alias="UniqueContributors")
    """The number of unique contributors who published data during this timestamp. This statistic is returned only if
    you included it in the Metrics array in your request."""

    max_contributor_value: Optional[float] = Field(default=UNSET, alias="MaxContributorValue")
    """The maximum value provided by one contributor during this timestamp. Each timestamp is evaluated separately, so
    the identity of the max contributor could be different for each timestamp. This statistic is returned only if you
    included it in the Metrics array in your request."""

    sample_count: Optional[float] = Field(default=UNSET, alias="SampleCount")
    """The number of occurrences that matched the rule during this data point. This statistic is returned only if you
    included it in the Metrics array in your request."""

    average: Optional[float] = Field(default=UNSET, alias="Average")
    """The average value from all contributors during the time period represented by that data point. This statistic is
    returned only if you included it in the Metrics array in your request."""

    sum: Optional[float] = Field(default=UNSET, alias="Sum")
    """The sum of the values from all contributors during the time period represented by that data point. This statistic
    is returned only if you included it in the Metrics array in your request."""

    minimum: Optional[float] = Field(default=UNSET, alias="Minimum")
    """The minimum value from a single contributor during the time period represented by that data point. This statistic
    is returned only if you included it in the Metrics array in your request."""

    maximum: Optional[float] = Field(default=UNSET, alias="Maximum")
    """The maximum value from a single occurence from a single contributor during the time period represented by that
    data point. This statistic is returned only if you included it in the Metrics array in your request."""


class InsightRuleMetricDatapointDict(TypedDict):
    timestamp: RFC3339DateTime
    unique_contributors: NotRequired[float]
    max_contributor_value: NotRequired[float]
    sample_count: NotRequired[float]
    average: NotRequired[float]
    sum: NotRequired[float]
    minimum: NotRequired[float]
    maximum: NotRequired[float]
