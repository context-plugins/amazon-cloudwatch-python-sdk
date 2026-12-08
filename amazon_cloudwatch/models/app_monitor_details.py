from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AppMonitorDetails(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the app monitor."""

    id: Optional[str] = UNSET
    """The unique ID of the app monitor."""

    version: Optional[str] = UNSET
    """The version of the app monitor."""


class AppMonitorDetailsDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    version: NotRequired[str]
