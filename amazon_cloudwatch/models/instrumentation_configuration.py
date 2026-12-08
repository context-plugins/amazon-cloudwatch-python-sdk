from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capture_configuration import CaptureConfiguration, CaptureConfigurationDict
from .enums.instrumentation_type_variant_fhrqtp import InstrumentationTypeVariantFhrqtpOrStr
from .location import Location, LocationDict


class InstrumentationConfiguration(SdkBaseModel):
    instrumentation_type: InstrumentationTypeVariantFhrqtpOrStr = Field(alias="InstrumentationType")
    """The type of instrumentation for this configuration."""

    service: str = Field(alias="Service")
    """The service that this instrumentation configuration targets."""

    environment: str = Field(alias="Environment")
    """The environment where the service is running."""

    signal_type: Literal["SNAPSHOT"] = Field(default="SNAPSHOT", alias="SignalType")
    """The telemetry signal type for this instrumentation configuration."""

    location: Location = Field(alias="Location")
    """Exactly one member is set."""

    location_hash: str = Field(alias="LocationHash")
    """The stable hash derived from the location that uniquely identifies this instrumentation point within the service
    and environment."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional short description of the instrumentation configuration."""

    expires_at: Optional[str] = Field(default=UNSET, alias="ExpiresAt")
    """The timestamp when this configuration expires."""

    attribute_filters: Optional[list[str]] = Field(default=UNSET, alias="AttributeFilters")
    """Client-side filters that determine which instances apply this instrumentation."""

    capture_configuration: CaptureConfiguration = Field(alias="CaptureConfiguration")
    """Exactly one member is set."""

    created_at: str = Field(alias="CreatedAt")
    """The timestamp when this instrumentation configuration was created."""

    arn: str = Field(alias="ARN")
    """ARN for the instrumentation configuration"""


class InstrumentationConfigurationDict(TypedDict):
    instrumentation_type: InstrumentationTypeVariantFhrqtpOrStr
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
