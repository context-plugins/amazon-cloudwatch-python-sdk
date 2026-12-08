from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDashboardsInput(SdkBaseModel):
    dashboard_names: list[str] = Field(alias="DashboardNames")
    """The dashboards to be deleted. This parameter is required."""


class DeleteDashboardsInputDict(TypedDict):
    dashboard_names: list[str]
