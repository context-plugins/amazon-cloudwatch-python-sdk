from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .internet_event_summary import InternetEventSummary, InternetEventSummaryDict


class ListInternetEventsOutput(SdkBaseModel):
    internet_events: list[InternetEventSummary] = Field(alias="InternetEvents")
    """A set of internet events returned for the list operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. You receive this token from a previous call."""


class ListInternetEventsOutputDict(TypedDict):
    internet_events: list[InternetEventSummaryDict]
    next_token: NotRequired[str]
