from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instrumentation_configuration_without_service_env import (
    InstrumentationConfigurationWithoutServiceEnv,
    InstrumentationConfigurationWithoutServiceEnvDict,
)


class InstrumentationConfigurationsPage(SdkBaseModel):
    service: str = Field(alias="Service")
    """The service name associated with the returned configurations."""

    environment: str = Field(alias="Environment")
    """The environment associated with the returned configurations."""

    changed: bool = Field(alias="Changed")
    """Indicates whether there are configuration changes since the provided SyncedAt timestamp."""

    latest_configurations: Optional[list[InstrumentationConfigurationWithoutServiceEnv]] = Field(
        default=UNSET, alias="LatestConfigurations"
    )
    """The current set of active instrumentation configurations for the service and environment. Items omit service and
    environment because they are provided in the request."""

    synced_at: str = Field(alias="SyncedAt")
    """The server timestamp to supply on the next sync call."""

    sync_interval: int = Field(alias="SyncInterval")
    """The suggested number of seconds to wait before the next sync request. This is at least 60 seconds to prevent
    excessive polling."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Pagination token to continue listing configurations when more results are available."""


class InstrumentationConfigurationsPageDict(TypedDict):
    service: str
    environment: str
    changed: bool
    latest_configurations: NotRequired[list[InstrumentationConfigurationWithoutServiceEnvDict]]
    synced_at: str
    sync_interval: int
    next_token: NotRequired[str]
