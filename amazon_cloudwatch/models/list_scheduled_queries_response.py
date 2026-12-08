from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_query_summary import ScheduledQuerySummary, ScheduledQuerySummaryDict


class ListScheduledQueriesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    scheduled_queries: Optional[list[ScheduledQuerySummary]] = Field(default=UNSET, alias="scheduledQueries")
    """An array of scheduled query summary information."""


class ListScheduledQueriesResponseDict(TypedDict):
    next_token: NotRequired[str]
    scheduled_queries: NotRequired[list[ScheduledQuerySummaryDict]]
