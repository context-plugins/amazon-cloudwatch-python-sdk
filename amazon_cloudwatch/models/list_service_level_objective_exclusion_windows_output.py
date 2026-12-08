from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .exclusion_window import ExclusionWindow, ExclusionWindowDict


class ListServiceLevelObjectiveExclusionWindowsOutput(SdkBaseModel):
    exclusion_windows: list[ExclusionWindow] = Field(alias="ExclusionWindows")
    """A list of exclusion windows configured for the SLO."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Include this value, if it was returned by the previous operation, to get the next set of service level
    objectives."""


class ListServiceLevelObjectiveExclusionWindowsOutputDict(TypedDict):
    exclusion_windows: list[ExclusionWindowDict]
    next_token: NotRequired[str]
