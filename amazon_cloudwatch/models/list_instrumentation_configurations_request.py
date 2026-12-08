from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instrumentation_type_list_instrumentation_configurations_request import (
    InstrumentationTypeListInstrumentationConfigurationsRequestOrStr,
)


class ListInstrumentationConfigurationsRequest(SdkBaseModel):
    service: str = Field(alias="Service")
    """The name of the service to retrieve instrumentation configurations for."""

    environment: str = Field(alias="Environment")
    """The environment that the service is running in."""

    instrumentation_type: InstrumentationTypeListInstrumentationConfigurationsRequestOrStr = Field(
        alias="InstrumentationType"
    )
    """Type of instrumentation configuration (BREAKPOINT or PROBE). Required to determine which backing store to
    query."""

    synced_at: Optional[str] = Field(default=UNSET, alias="SyncedAt")
    """The timestamp from the last successful sync. When provided, the response returns Changed as false if nothing is
    new since this time, or returns the latest configurations when changes exist."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of configurations to return in one call. The default is 50 and the maximum is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Use the token returned by a previous call to retrieve the next page of configurations."""


class ListInstrumentationConfigurationsRequestDict(TypedDict):
    service: str
    environment: str
    instrumentation_type: InstrumentationTypeListInstrumentationConfigurationsRequestOrStr
    synced_at: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
