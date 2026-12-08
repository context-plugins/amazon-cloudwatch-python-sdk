from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class InsightRuleContributorDatapoint(SdkBaseModel):
    timestamp: RFC3339DateTime = Field(alias="Timestamp")
    """The timestamp of the data point."""

    approximate_value: float = Field(alias="ApproximateValue")
    """The approximate value that this contributor added during this timestamp."""


class InsightRuleContributorDatapointDict(TypedDict):
    timestamp: RFC3339DateTime
    approximate_value: float
