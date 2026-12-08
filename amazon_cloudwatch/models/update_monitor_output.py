from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateMonitorOutput(SdkBaseModel):
    monitor_arn: str = Field(alias="MonitorArn")
    """The Amazon Resource Name (ARN) of the monitor."""

    status: str = Field(alias="Status")
    """The status of a monitor."""


class UpdateMonitorOutputDict(TypedDict):
    monitor_arn: str
    status: str
