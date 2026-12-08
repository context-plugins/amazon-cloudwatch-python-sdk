from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDashboardInput(SdkBaseModel):
    dashboard_name: str = Field(alias="DashboardName")
    """The name of the dashboard to be described."""


class GetDashboardInputDict(TypedDict):
    dashboard_name: str
