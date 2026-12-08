from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unprocessed_status_event import UnprocessedStatusEvent, UnprocessedStatusEventDict


class ReportInstrumentationConfigurationStatusResponse(SdkBaseModel):
    service: str = Field(alias="Service")
    """The service name echoed from the request."""

    environment: str = Field(alias="Environment")
    """The environment echoed from the request."""

    unprocessed_status_events: list[UnprocessedStatusEvent] = Field(alias="UnprocessedStatusEvents")
    """Status events that failed to be processed. Each entry includes the configuration identifiers, status, timestamp,
    and a reason for the failure."""


class ReportInstrumentationConfigurationStatusResponseDict(TypedDict):
    service: str
    environment: str
    unprocessed_status_events: list[UnprocessedStatusEventDict]
