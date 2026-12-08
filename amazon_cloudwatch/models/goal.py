from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .interval import Interval, IntervalDict


class Goal(SdkBaseModel):
    interval: Optional[Interval] = Field(default=UNSET, alias="Interval")
    """Exactly one member is set."""

    attainment_goal: Optional[float] = Field(default=UNSET, alias="AttainmentGoal")
    """The threshold that determines if the goal is being met. If this is a period-based SLO, the attainment goal is the
    percentage of good periods that meet the threshold requirements to the total periods within the interval. For
    example, an attainment goal of 99.9% means that within your interval, you are targeting 99.9% of the periods to be
    in healthy state. If this is a request-based SLO, the attainment goal is the percentage of requests that must be
    successful to meet the attainment goal. If you omit this parameter, 99 is used to represent 99% as the attainment
    goal."""

    warning_threshold: Optional[float] = Field(default=UNSET, alias="WarningThreshold")
    """The percentage of remaining budget over total budget that you want to get warnings for. If you omit this
    parameter, the default of 50.0 is used."""


class GoalDict(TypedDict):
    interval: NotRequired[IntervalDict]
    attainment_goal: NotRequired[float]
    warning_threshold: NotRequired[float]
