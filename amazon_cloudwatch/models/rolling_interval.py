from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.duration_unit import DurationUnitOrStr


class RollingInterval(SdkBaseModel):
    duration_unit: DurationUnitOrStr = Field(alias="DurationUnit")
    """Specifies the rolling interval unit."""

    duration: int = Field(alias="Duration")
    """Specifies the duration of each rolling interval. For example, if Duration is 7 and DurationUnit is DAY, each
    rolling interval is seven days."""


class RollingIntervalDict(TypedDict):
    duration_unit: DurationUnitOrStr
    duration: int
