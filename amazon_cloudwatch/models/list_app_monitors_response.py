from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app_monitor_summary import AppMonitorSummary, AppMonitorSummaryDict


class ListAppMonitorsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that you can use in a subsequent operation to retrieve the next set of results."""

    app_monitor_summaries: Optional[list[AppMonitorSummary]] = Field(default=UNSET, alias="AppMonitorSummaries")
    """An array of structures that contain information about the returned app monitors."""


class ListAppMonitorsResponseDict(TypedDict):
    next_token: NotRequired[str]
    app_monitor_summaries: NotRequired[list[AppMonitorSummaryDict]]
