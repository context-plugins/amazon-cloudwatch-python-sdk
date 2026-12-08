from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .wall_clock_window import WallClockWindow, WallClockWindowDict


class EvaluationWindow(SdkBaseModel):
    """Exactly one member is set."""

    wall_clock_window: Optional[WallClockWindow] = Field(default=UNSET, alias="WallClockWindow")
    sliding_window: Optional[dict[str, Any]] = Field(default=UNSET, alias="SlidingWindow")


class EvaluationWindowDict(TypedDict):
    wall_clock_window: NotRequired[WallClockWindowDict]
    sliding_window: NotRequired[dict[str, Any]]
