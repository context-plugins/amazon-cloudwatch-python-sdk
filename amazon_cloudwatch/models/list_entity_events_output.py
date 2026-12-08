from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .change_event import ChangeEvent, ChangeEventDict


class ListEntityEventsOutput(SdkBaseModel):
    start_time: str = Field(alias="StartTime")
    """The start of the time period that the returned change events apply to. When used in a raw HTTP Query API, it is
    formatted as epoch time in seconds. For example: 1698778057"""

    end_time: str = Field(alias="EndTime")
    """The end of the time period that the returned change events apply to. When used in a raw HTTP Query API, it is
    formatted as epoch time in seconds. For example: 1698778057"""

    change_events: list[ChangeEvent] = Field(alias="ChangeEvents")
    """An array of structures, where each structure contains information about one change event that occurred for the
    specified entity during the requested time period."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Include this value in your next use of this API to get the next set of change events."""


class ListEntityEventsOutputDict(TypedDict):
    start_time: str
    end_time: str
    change_events: list[ChangeEventDict]
    next_token: NotRequired[str]
