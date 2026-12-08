from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dashboard_entry import DashboardEntry, DashboardEntryDict


class ListDashboardsOutput(SdkBaseModel):
    dashboard_entries: Optional[list[DashboardEntry]] = Field(default=UNSET, alias="DashboardEntries")
    """The list of matching dashboards."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token that marks the start of the next batch of returned results."""


class ListDashboardsOutputDict(TypedDict):
    dashboard_entries: NotRequired[list[DashboardEntryDict]]
    next_token: NotRequired[str]
