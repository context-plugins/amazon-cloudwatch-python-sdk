from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.duration_unit_calendar_interval import DurationUnitCalendarIntervalOrStr


class CalendarInterval(SdkBaseModel):
    start_time: str = Field(alias="StartTime")
    """The date and time when you want the first interval to start. Be sure to choose a time that configures the
    intervals the way that you want. For example, if you want weekly intervals starting on Mondays at 6 a.m., be sure to
    specify a start time that is a Monday at 6 a.m. When used in a raw HTTP Query API, it is formatted as be epoch time
    in seconds. For example: 1698778057 As soon as one calendar interval ends, another automatically begins."""

    duration_unit: DurationUnitCalendarIntervalOrStr = Field(alias="DurationUnit")
    """Specifies the calendar interval unit."""

    duration: int = Field(alias="Duration")
    """Specifies the duration of each calendar interval. For example, if Duration is 1 and DurationUnit is MONTH, each
    interval is one month, aligned with the calendar."""


class CalendarIntervalDict(TypedDict):
    start_time: str
    duration_unit: DurationUnitCalendarIntervalOrStr
    duration: int
