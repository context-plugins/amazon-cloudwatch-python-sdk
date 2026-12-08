from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_log_group_summary import AggregateLogGroupSummary, AggregateLogGroupSummaryDict


class ListAggregateLogGroupSummariesResponse(SdkBaseModel):
    aggregate_log_group_summaries: Optional[list[AggregateLogGroupSummary]] = Field(
        default=UNSET, alias="aggregateLogGroupSummaries"
    )
    """The list of aggregate log group summaries grouped by the specified data source characteristics."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListAggregateLogGroupSummariesResponseDict(TypedDict):
    aggregate_log_group_summaries: NotRequired[list[AggregateLogGroupSummaryDict]]
    next_token: NotRequired[str]
