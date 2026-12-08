from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capture_configuration import CaptureConfiguration, CaptureConfigurationDict
from .enums.instrumentation_type_create_instrumentation_configuration_response import (
    InstrumentationTypeCreateInstrumentationConfigurationResponseOrStr,
)
from .location import Location, LocationDict


class CreateInstrumentationConfigurationResponse(SdkBaseModel):
    instrumentation_type: InstrumentationTypeCreateInstrumentationConfigurationResponseOrStr = Field(
        alias="InstrumentationType"
    )
    """The type of instrumentation that was created, echoed from the request."""

    service: str = Field(alias="Service")
    """The service name for the instrumentation configuration, echoed from the request."""

    environment: str = Field(alias="Environment")
    """The environment for the instrumentation configuration, echoed from the request."""

    signal_type: Literal["SNAPSHOT"] = Field(default="SNAPSHOT", alias="SignalType")
    """The telemetry signal type for the instrumentation configuration, echoed from the request."""

    location: Location = Field(alias="Location")
    """Exactly one member is set."""

    location_hash: str = Field(alias="LocationHash")
    """A stable hash computed from the location that uniquely identifies this instrumentation point within the service,
    environment, and signal type."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The optional description that was stored with the instrumentation configuration."""

    expires_at: Optional[str] = Field(default=UNSET, alias="ExpiresAt")
    """The timestamp after which this configuration is no longer served to clients. Present only for BREAKPOINT
    configurations; PROBE configurations do not expire."""

    attribute_filters: Optional[list[str]] = Field(default=UNSET, alias="AttributeFilters")
    """The attribute filters returned with the configuration so SDKs can perform client-side targeting."""

    capture_configuration: CaptureConfiguration = Field(alias="CaptureConfiguration")
    """Exactly one member is set."""

    created_at: str = Field(alias="CreatedAt")
    """The server-generated creation timestamp for this instrumentation configuration."""

    arn: str = Field(alias="ARN")
    """ARN for the created instrumentation configuration"""


class CreateInstrumentationConfigurationResponseDict(TypedDict):
    instrumentation_type: InstrumentationTypeCreateInstrumentationConfigurationResponseOrStr
    service: str
    environment: str
    signal_type: Literal["SNAPSHOT"]
    location: LocationDict
    location_hash: str
    description: NotRequired[str]
    expires_at: NotRequired[str]
    attribute_filters: NotRequired[list[str]]
    capture_configuration: CaptureConfigurationDict
    created_at: str
    arn: str
