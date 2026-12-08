from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Monitor(SdkBaseModel):
    monitor_name: str = Field(alias="MonitorName")
    """The name of the monitor."""

    monitor_arn: str = Field(alias="MonitorArn")
    """The Amazon Resource Name (ARN) of the monitor."""

    status: str = Field(alias="Status")
    """The status of a monitor."""

    processing_status: Optional[str] = Field(default=UNSET, alias="ProcessingStatus")
    """The health of data processing for the monitor."""


class MonitorDict(TypedDict):
    monitor_name: str
    monitor_arn: str
    status: str
    processing_status: NotRequired[str]
