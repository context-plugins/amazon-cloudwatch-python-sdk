from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScheduleConfiguration(SdkBaseModel):
    schedule_expression: str = Field(alias="ScheduleExpression")
    """The schedule expression that defines how often the underlying CloudWatch Logs scheduled query runs. Specify a
    rate() expression, for example rate(5 minutes)."""

    start_time_offset: int = Field(alias="StartTimeOffset")
    """The offset, in seconds, before the scheduled execution time at which the query time range begins. For example, an
    offset of 360 (6 minutes) on a query running at 12:05:00 starts the query time range at 11:59:00."""

    end_time_offset: Optional[int] = Field(default=UNSET, alias="EndTimeOffset")
    """The offset, in seconds, before the scheduled execution time at which the query time range ends. Must be
    non-negative and less than StartTimeOffset. The default is 0."""


class ScheduleConfigurationDict(TypedDict):
    schedule_expression: str
    start_time_offset: int
    end_time_offset: NotRequired[int]
