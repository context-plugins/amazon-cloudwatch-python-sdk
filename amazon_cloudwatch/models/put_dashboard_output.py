from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dashboard_validation_message import DashboardValidationMessage, DashboardValidationMessageDict


class PutDashboardOutput(SdkBaseModel):
    dashboard_validation_messages: Optional[list[DashboardValidationMessage]] = Field(
        default=UNSET, alias="DashboardValidationMessages"
    )
    """If the input for PutDashboard was correct and the dashboard was successfully created or modified, this result is
    empty. If this result includes only warning messages, then the input was valid enough for the dashboard to be
    created or modified, but some elements of the dashboard might not render. If this result includes error messages,
    the input was not valid and the operation failed."""


class PutDashboardOutputDict(TypedDict):
    dashboard_validation_messages: NotRequired[list[DashboardValidationMessageDict]]
