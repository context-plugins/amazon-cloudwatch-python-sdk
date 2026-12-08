from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app_monitor import AppMonitor, AppMonitorDict


class GetAppMonitorResponse(SdkBaseModel):
    app_monitor: Optional[AppMonitor] = Field(default=UNSET, alias="AppMonitor")


class GetAppMonitorResponseDict(TypedDict):
    app_monitor: NotRequired[AppMonitorDict]
