from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .syslog_configuration import SyslogConfiguration, SyslogConfigurationDict


class ListSyslogConfigurationsResponse(SdkBaseModel):
    syslog_configurations: Optional[list[SyslogConfiguration]] = Field(default=UNSET, alias="syslogConfigurations")
    """The list of syslog configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of items to return. The token expires after 24 hours."""


class ListSyslogConfigurationsResponseDict(TypedDict):
    syslog_configurations: NotRequired[list[SyslogConfigurationDict]]
    next_token: NotRequired[str]
