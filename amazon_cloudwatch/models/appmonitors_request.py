from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app_monitor_details import AppMonitorDetails, AppMonitorDetailsDict
from .rum_event import RumEvent, RumEventDict
from .user_details import UserDetails, UserDetailsDict


class AppmonitorsRequest(SdkBaseModel):
    batch_id: str = Field(alias="BatchId")
    """A unique identifier for this batch of RUM event data."""

    app_monitor_details: AppMonitorDetails = Field(alias="AppMonitorDetails")
    user_details: UserDetails = Field(alias="UserDetails")
    rum_events: list[RumEvent] = Field(alias="RumEvents")
    """An array of structures that contain the telemetry event data."""

    alias: Optional[str] = Field(default=UNSET, alias="Alias")
    """If the app monitor uses a resource-based policy that requires PutRumEvents requests to specify a certain alias,
    specify that alias here. This alias will be compared to the rum:alias context key in the resource-based policy. For
    more information, see Using resource-based policies with CloudWatch RUM."""


class AppmonitorsRequestDict(TypedDict):
    batch_id: str
    app_monitor_details: AppMonitorDetailsDict
    user_details: UserDetailsDict
    rum_events: list[RumEventDict]
    alias: NotRequired[str]
