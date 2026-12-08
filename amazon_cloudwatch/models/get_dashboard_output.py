from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDashboardOutput(SdkBaseModel):
    dashboard_arn: Optional[str] = Field(default=UNSET, alias="DashboardArn")
    """The Amazon Resource Name (ARN) of the dashboard."""

    dashboard_body: Optional[str] = Field(default=UNSET, alias="DashboardBody")
    """The detailed information about the dashboard, including what widgets are included and their location on the
    dashboard. For more information about the DashboardBody syntax, see Dashboard Body Structure and Syntax."""

    dashboard_name: Optional[str] = Field(default=UNSET, alias="DashboardName")
    """The name of the dashboard."""


class GetDashboardOutputDict(TypedDict):
    dashboard_arn: NotRequired[str]
    dashboard_body: NotRequired[str]
    dashboard_name: NotRequired[str]
