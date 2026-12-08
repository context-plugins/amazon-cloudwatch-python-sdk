from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dashboard_validation_message import DashboardValidationMessage, DashboardValidationMessageDict


class DashboardInvalidInputErrorError(SdkBaseModel):
    message: Optional[str] = UNSET
    dashboard_validation_messages: Optional[list[DashboardValidationMessage]] = Field(
        default=UNSET, alias="dashboardValidationMessages"
    )


class DashboardInvalidInputErrorErrorDict(TypedDict):
    message: NotRequired[str]
    dashboard_validation_messages: NotRequired[list[DashboardValidationMessageDict]]
