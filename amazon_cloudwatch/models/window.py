from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.duration_unit_window import DurationUnitWindowOrStr


class Window(SdkBaseModel):
    duration_unit: DurationUnitWindowOrStr = Field(alias="DurationUnit")
    """The unit of time for the exclusion window duration. Valid values: MINUTE, HOUR, DAY, MONTH."""

    duration: int = Field(alias="Duration")
    """The number of time units for the exclusion window length."""


class WindowDict(TypedDict):
    duration_unit: DurationUnitWindowOrStr
    duration: int
