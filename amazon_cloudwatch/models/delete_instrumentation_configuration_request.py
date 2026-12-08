from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.instrumentation_type_delete_instrumentation_configuration_request import (
    InstrumentationTypeDeleteInstrumentationConfigurationRequestOrStr,
)
from .location_identifier import LocationIdentifier, LocationIdentifierDict


class DeleteInstrumentationConfigurationRequest(SdkBaseModel):
    instrumentation_type: InstrumentationTypeDeleteInstrumentationConfigurationRequestOrStr = Field(
        alias="InstrumentationType"
    )
    """Type of instrumentation configuration (BREAKPOINT or PROBE). Required to identify the configuration to delete."""

    service: str = Field(alias="Service")
    """Service name for the instrumentation configuration."""

    environment: str = Field(alias="Environment")
    """Environment name for the instrumentation configuration."""

    signal_type: Literal["SNAPSHOT"] = Field(default="SNAPSHOT", alias="SignalType")
    """Signal type for the instrumentation configuration."""

    location_identifier: LocationIdentifier = Field(alias="LocationIdentifier")
    """Exactly one member is set."""


class DeleteInstrumentationConfigurationRequestDict(TypedDict):
    instrumentation_type: InstrumentationTypeDeleteInstrumentationConfigurationRequestOrStr
    service: str
    environment: str
    signal_type: Literal["SNAPSHOT"]
    location_identifier: LocationIdentifierDict
