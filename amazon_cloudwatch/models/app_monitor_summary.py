from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AppMonitorSummary(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of this app monitor."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique ID of this app monitor."""

    created: Optional[str] = Field(default=UNSET, alias="Created")
    """The date and time that the app monitor was created."""

    last_modified: Optional[str] = Field(default=UNSET, alias="LastModified")
    """The date and time of the most recent changes to this app monitor's configuration."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The current state of this app monitor."""

    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """The platform type for this app monitor. Valid values are Web for web applications, Android for Android
    applications, and iOS for IOS applications."""


class AppMonitorSummaryDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    created: NotRequired[str]
    last_modified: NotRequired[str]
    state: NotRequired[str]
    platform: NotRequired[str]
