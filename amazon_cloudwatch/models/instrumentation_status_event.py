from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_cause import ErrorCauseOrStr


class InstrumentationStatusEvent(SdkBaseModel):
    time: str = Field(alias="Time")
    """The time when the status was reported, rounded to the nearest minute."""

    error_cause: Optional[ErrorCauseOrStr] = Field(default=UNSET, alias="ErrorCause")
    """The error cause when the status is ERROR."""


class InstrumentationStatusEventDict(TypedDict):
    time: str
    error_cause: NotRequired[ErrorCauseOrStr]
