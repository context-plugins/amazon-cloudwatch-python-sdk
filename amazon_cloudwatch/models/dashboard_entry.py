from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DashboardEntry(SdkBaseModel):
    dashboard_name: Optional[str] = Field(default=UNSET, alias="DashboardName")
    """The name of the dashboard."""

    dashboard_arn: Optional[str] = Field(default=UNSET, alias="DashboardArn")
    """The Amazon Resource Name (ARN) of the dashboard."""

    last_modified: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModified")
    """The time stamp of when the dashboard was last modified, either by an API call or through the console. This number
    is expressed as the number of milliseconds since Jan 1, 1970 00:00:00 UTC."""

    size: Optional[int] = Field(default=UNSET, alias="Size")
    """The size of the dashboard, in bytes."""


class DashboardEntryDict(TypedDict):
    dashboard_name: NotRequired[str]
    dashboard_arn: NotRequired[str]
    last_modified: NotRequired[RFC3339DateTime]
    size: NotRequired[int]
