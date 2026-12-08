from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capture_configuration import CaptureConfiguration, CaptureConfigurationDict
from .enums.instrumentation_type_create_instrumentation_configuration_request import (
    InstrumentationTypeCreateInstrumentationConfigurationRequestOrStr,
)
from .location import Location, LocationDict
from .tag_model import TagModel, TagModelDict


class CreateInstrumentationConfigurationRequest(SdkBaseModel):
    instrumentation_type: InstrumentationTypeCreateInstrumentationConfigurationRequestOrStr = Field(
        alias="InstrumentationType"
    )
    """Type of instrumentation: BREAKPOINT (temporary) or PROBE (permanent)"""

    service: str = Field(alias="Service")
    """The name of the service to instrument. This should match the service.name resource attribute reported by the
    application."""

    environment: str = Field(alias="Environment")
    """The environment that the service is running in, such as eks:cluster-prod/namespace or ec2:production."""

    signal_type: Literal["SNAPSHOT"] = Field(default="SNAPSHOT", alias="SignalType")
    """The telemetry signal type to emit for this instrumentation. The supported value is SNAPSHOT."""

    location: Location = Field(alias="Location")
    """Exactly one member is set."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional short description (up to 50 characters) that explains the purpose of this instrumentation."""

    expires_at: Optional[str] = Field(default=UNSET, alias="ExpiresAt")
    """For BREAKPOINT: optional, defaults to 24 hours, must be between 5 min and 24 hours. For PROBE: not supported.
    PROBE configurations are permanent and persist until explicitly deleted."""

    attribute_filters: Optional[list[str]] = Field(default=UNSET, alias="AttributeFilters")
    """Client-side filters that target specific instances. Each object in the array is AND-matched on its keys, and
    multiple objects are OR-matched to decide where to apply the instrumentation."""

    capture_configuration: CaptureConfiguration = Field(alias="CaptureConfiguration")
    """Exactly one member is set."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """An optional list of key-value pairs to associate with the instrumentation configuration. Tags can help you
    organize and categorize your resources."""


class CreateInstrumentationConfigurationRequestDict(TypedDict):
    instrumentation_type: InstrumentationTypeCreateInstrumentationConfigurationRequestOrStr
    service: str
    environment: str
    signal_type: Literal["SNAPSHOT"]
    location: LocationDict
    description: NotRequired[str]
    expires_at: NotRequired[str]
    attribute_filters: NotRequired[list[str]]
    capture_configuration: CaptureConfigurationDict
    tags: NotRequired[list[TagModelDict]]
