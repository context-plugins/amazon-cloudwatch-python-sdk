from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_cause_instrumentation_configuration_status_report import (
    ErrorCauseInstrumentationConfigurationStatusReportOrStr,
)
from .enums.instrumentation_type_instrumentation_configuration_status_report import (
    InstrumentationTypeInstrumentationConfigurationStatusReportOrStr,
)
from .enums.status_instrumentation_configuration_status_report import (
    StatusInstrumentationConfigurationStatusReportOrStr,
)


class InstrumentationConfigurationStatusReport(SdkBaseModel):
    instrumentation_type: InstrumentationTypeInstrumentationConfigurationStatusReportOrStr = Field(
        alias="InstrumentationType"
    )
    """The type of instrumentation configuration being reported."""

    signal_type: Literal["SNAPSHOT"] = Field(default="SNAPSHOT", alias="SignalType")
    """The telemetry signal type for this instrumentation configuration."""

    location_hash: str = Field(alias="LocationHash")
    """The stable hash of the instrumentation location that identifies the configuration being reported."""

    status: StatusInstrumentationConfigurationStatusReportOrStr = Field(alias="Status")
    """The status of the instrumentation configuration: READY, ERROR, ACTIVE, or DISABLED."""

    time: str = Field(alias="Time")
    """The timestamp when the status event occurred."""

    error_cause: Optional[ErrorCauseInstrumentationConfigurationStatusReportOrStr] = Field(
        default=UNSET, alias="ErrorCause"
    )
    """The error cause when the status is ERROR, such as the file or method not being found."""


class InstrumentationConfigurationStatusReportDict(TypedDict):
    instrumentation_type: InstrumentationTypeInstrumentationConfigurationStatusReportOrStr
    signal_type: Literal["SNAPSHOT"]
    location_hash: str
    status: StatusInstrumentationConfigurationStatusReportOrStr
    time: str
    error_cause: NotRequired[ErrorCauseInstrumentationConfigurationStatusReportOrStr]
