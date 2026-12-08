from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .calendar_interval import CalendarInterval, CalendarIntervalDict
from .rolling_interval import RollingInterval, RollingIntervalDict


class Interval(SdkBaseModel):
    """Exactly one member is set."""

    rolling_interval: Optional[RollingInterval] = Field(default=UNSET, alias="RollingInterval")
    calendar_interval: Optional[CalendarInterval] = Field(default=UNSET, alias="CalendarInterval")


class IntervalDict(TypedDict):
    rolling_interval: NotRequired[RollingIntervalDict]
    calendar_interval: NotRequired[CalendarIntervalDict]
