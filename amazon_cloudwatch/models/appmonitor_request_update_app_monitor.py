from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app_monitor_configuration import AppMonitorConfiguration, AppMonitorConfigurationDict
from .custom_events import CustomEvents, CustomEventsDict
from .deobfuscation_configuration import DeobfuscationConfiguration, DeobfuscationConfigurationDict


class AppmonitorRequestUpdateAppMonitor(SdkBaseModel):
    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The top-level internet domain name for which your application has administrative authority."""

    domain_list: Optional[list[str]] = Field(default=UNSET, alias="DomainList")
    """List the domain names for which your application has administrative authority. The UpdateAppMonitor allows either
    the domain or the domain list."""

    app_monitor_configuration: Optional[AppMonitorConfiguration] = Field(default=UNSET, alias="AppMonitorConfiguration")
    cw_log_enabled: Optional[bool] = Field(default=UNSET, alias="CwLogEnabled")
    """Data collected by RUM is kept by RUM for 30 days and then deleted. This parameter specifies whether RUM sends a
    copy of this telemetry data to Amazon CloudWatch Logs in your account. This enables you to keep the telemetry data
    for more than 30 days, but it does incur Amazon CloudWatch Logs charges."""

    custom_events: Optional[CustomEvents] = Field(default=UNSET, alias="CustomEvents")
    deobfuscation_configuration: Optional[DeobfuscationConfiguration] = Field(
        default=UNSET, alias="DeobfuscationConfiguration"
    )


class AppmonitorRequestUpdateAppMonitorDict(TypedDict):
    domain: NotRequired[str]
    domain_list: NotRequired[list[str]]
    app_monitor_configuration: NotRequired[AppMonitorConfigurationDict]
    cw_log_enabled: NotRequired[bool]
    custom_events: NotRequired[CustomEventsDict]
    deobfuscation_configuration: NotRequired[DeobfuscationConfigurationDict]
