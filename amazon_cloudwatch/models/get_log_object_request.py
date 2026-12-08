from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetLogObjectRequest(SdkBaseModel):
    unmask: Optional[bool] = UNSET
    """A boolean flag that indicates whether to unmask sensitive log data. When set to true, any masked or redacted data
    in the log object will be displayed in its original form. Default is false."""

    log_object_pointer: str = Field(alias="logObjectPointer")
    """A pointer to the specific log object to retrieve. This is a required parameter that uniquely identifies the log
    object within CloudWatch Logs. The pointer is typically obtained from a previous query or filter operation."""


class GetLogObjectRequestDict(TypedDict):
    unmask: NotRequired[bool]
    log_object_pointer: str
