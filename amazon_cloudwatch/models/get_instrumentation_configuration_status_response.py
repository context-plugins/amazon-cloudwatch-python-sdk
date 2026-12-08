from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_get_instrumentation_configuration_status_response import (
    StatusGetInstrumentationConfigurationStatusResponseOrStr,
)
from .instrumentation_status_event import InstrumentationStatusEvent, InstrumentationStatusEventDict
from .location import Location, LocationDict


class GetInstrumentationConfigurationStatusResponse(SdkBaseModel):
    service: str = Field(alias="Service")
    """The service name echoed from the request."""

    environment: str = Field(alias="Environment")
    """The environment echoed from the request."""

    signal_type: Literal["SNAPSHOT"] = Field(default="SNAPSHOT", alias="SignalType")
    """The telemetry signal type echoed from the request."""

    location: Location = Field(alias="Location")
    """Exactly one member is set."""

    status: StatusGetInstrumentationConfigurationStatusResponseOrStr = Field(alias="Status")
    """The status that was queried. If not specified in the request, this is ACTIVE."""

    events: list[InstrumentationStatusEvent] = Field(alias="Events")
    """The list of status events within the requested time window, sorted with the most recent first. Error events
    include an error cause."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Pagination token to continue retrieving status events."""


class GetInstrumentationConfigurationStatusResponseDict(TypedDict):
    service: str
    environment: str
    signal_type: Literal["SNAPSHOT"]
    location: LocationDict
    status: StatusGetInstrumentationConfigurationStatusResponseOrStr
    events: list[InstrumentationStatusEventDict]
    next_token: NotRequired[str]
