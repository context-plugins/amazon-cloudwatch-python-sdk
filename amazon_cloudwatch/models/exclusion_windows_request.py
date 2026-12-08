from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .exclusion_window import ExclusionWindow, ExclusionWindowDict


class ExclusionWindowsRequest(SdkBaseModel):
    slo_ids: list[str] = Field(alias="SloIds")
    """The list of SLO IDs to add or remove exclusion windows from."""

    add_exclusion_windows: Optional[list[ExclusionWindow]] = Field(default=UNSET, alias="AddExclusionWindows")
    """A list of exclusion windows to add to the specified SLOs. You can add up to 10 exclusion windows per SLO."""

    remove_exclusion_windows: Optional[list[ExclusionWindow]] = Field(default=UNSET, alias="RemoveExclusionWindows")
    """A list of exclusion windows to remove from the specified SLOs. The window configuration must match an existing
    exclusion window."""


class ExclusionWindowsRequestDict(TypedDict):
    slo_ids: list[str]
    add_exclusion_windows: NotRequired[list[ExclusionWindowDict]]
    remove_exclusion_windows: NotRequired[list[ExclusionWindowDict]]
