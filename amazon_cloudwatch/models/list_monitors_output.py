from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .monitor import Monitor, MonitorDict


class ListMonitorsOutput(SdkBaseModel):
    monitors: list[Monitor] = Field(alias="Monitors")
    """A list of monitors."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. You receive this token from a previous call."""


class ListMonitorsOutputDict(TypedDict):
    monitors: list[MonitorDict]
    next_token: NotRequired[str]
