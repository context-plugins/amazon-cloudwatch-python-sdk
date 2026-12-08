from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.failed_reason import FailedReasonOrStr
from .enums.instrumentation_type_unprocessed_status_event import InstrumentationTypeUnprocessedStatusEventOrStr
from .enums.status_unprocessed_status_event import StatusUnprocessedStatusEventOrStr


class UnprocessedStatusEvent(SdkBaseModel):
    instrumentation_type: InstrumentationTypeUnprocessedStatusEventOrStr = Field(alias="InstrumentationType")
    """The type of instrumentation configuration for the unprocessed status event."""

    signal_type: Literal["SNAPSHOT"] = Field(default="SNAPSHOT", alias="SignalType")
    """The telemetry signal type for the unprocessed status event."""

    location_hash: str = Field(alias="LocationHash")
    """The stable hash of the instrumentation location for the unprocessed event."""

    status: StatusUnprocessedStatusEventOrStr = Field(alias="Status")
    """The status that failed to be processed."""

    time: str = Field(alias="Time")
    """The timestamp of the status event that failed to be processed."""

    failed_reason: FailedReasonOrStr = Field(alias="FailedReason")
    """The reason why this status event could not be processed, such as throttling or validation errors."""


class UnprocessedStatusEventDict(TypedDict):
    instrumentation_type: InstrumentationTypeUnprocessedStatusEventOrStr
    signal_type: Literal["SNAPSHOT"]
    location_hash: str
    status: StatusUnprocessedStatusEventOrStr
    time: str
    failed_reason: FailedReasonOrStr
