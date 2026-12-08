from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CwLog(SdkBaseModel):
    cw_log_enabled: Optional[bool] = Field(default=UNSET, alias="CwLogEnabled")
    """Indicated whether the app monitor stores copies of the data that RUM collects in CloudWatch Logs."""

    cw_log_group: Optional[str] = Field(default=UNSET, alias="CwLogGroup")
    """The name of the log group where the copies are stored."""


class CwLogDict(TypedDict):
    cw_log_enabled: NotRequired[bool]
    cw_log_group: NotRequired[str]
