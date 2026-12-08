from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instrumentation_type_variant_dgqviu import InstrumentationTypeVariantDgqviuOrStr
from .enums.status_get_instrumentation_configuration_status_request import (
    StatusGetInstrumentationConfigurationStatusRequestOrStr,
)
from .location_identifier import LocationIdentifier, LocationIdentifierDict


class GetInstrumentationConfigurationStatusRequest(SdkBaseModel):
    instrumentation_type: InstrumentationTypeVariantDgqviuOrStr = Field(alias="InstrumentationType")
    """Type of instrumentation configuration (BREAKPOINT or PROBE). Required to identify the configuration to
    retrieve."""

    service: str = Field(alias="Service")
    """Service name for the instrumentation configuration."""

    environment: str = Field(alias="Environment")
    """Environment name for the instrumentation configuration."""

    signal_type: Literal["SNAPSHOT"] = Field(default="SNAPSHOT", alias="SignalType")
    """Signal type for the instrumentation configuration."""

    location_identifier: LocationIdentifier = Field(alias="LocationIdentifier")
    """Exactly one member is set."""

    status: Optional[StatusGetInstrumentationConfigurationStatusRequestOrStr] = Field(default=UNSET, alias="Status")
    """The single status to query for. If omitted, only ACTIVE status events are returned."""

    start_time: Optional[str] = Field(default=UNSET, alias="StartTime")
    """The start of the time range to retrieve status events for. StartTime and EndTime must both be provided together
    or both be omitted. When both are omitted, the time range defaults to the last hour."""

    end_time: Optional[str] = Field(default=UNSET, alias="EndTime")
    """The end of the time range to retrieve status events for. StartTime and EndTime must both be provided together or
    both be omitted. When both are omitted, the time range defaults to the last hour."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of status events to return in one call. The default is 60."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Use the token returned by a previous call to retrieve the next page of status events."""


class GetInstrumentationConfigurationStatusRequestDict(TypedDict):
    instrumentation_type: InstrumentationTypeVariantDgqviuOrStr
    service: str
    environment: str
    signal_type: Literal["SNAPSHOT"]
    location_identifier: LocationIdentifierDict
    status: NotRequired[StatusGetInstrumentationConfigurationStatusRequestOrStr]
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
