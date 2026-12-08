from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app_monitor_configuration import AppMonitorConfiguration, AppMonitorConfigurationDict
from .custom_events import CustomEvents, CustomEventsDict
from .deobfuscation_configuration import DeobfuscationConfiguration, DeobfuscationConfigurationDict


class AppmonitorRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """A name for the app monitor."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The top-level internet domain name for which your application has administrative authority."""

    domain_list: Optional[list[str]] = Field(default=UNSET, alias="DomainList")
    """List the domain names for which your application has administrative authority. The CreateAppMonitor requires
    either the domain or the domain list."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Assigns one or more tags (key-value pairs) to the app monitor. Tags can help you organize and categorize your
    resources. You can also use them to scope user permissions by granting a user permission to access or change only
    resources with certain tag values. Tags don't have any semantic meaning to Amazon Web Services and are interpreted
    strictly as strings of characters. You can associate as many as 50 tags with an app monitor. For more information,
    see Tagging Amazon Web Services resources."""

    app_monitor_configuration: Optional[AppMonitorConfiguration] = Field(default=UNSET, alias="AppMonitorConfiguration")
    cw_log_enabled: Optional[bool] = Field(default=UNSET, alias="CwLogEnabled")
    """Data collected by RUM is kept by RUM for 30 days and then deleted. This parameter specifies whether RUM sends a
    copy of this telemetry data to Amazon CloudWatch Logs in your account. This enables you to keep the telemetry data
    for more than 30 days, but it does incur Amazon CloudWatch Logs charges. If you omit this parameter, the default is
    false."""

    custom_events: Optional[CustomEvents] = Field(default=UNSET, alias="CustomEvents")
    deobfuscation_configuration: Optional[DeobfuscationConfiguration] = Field(
        default=UNSET, alias="DeobfuscationConfiguration"
    )
    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """The platform type for the app monitor. Valid values are Web for web applications, Android for Android
    applications, and iOS for IOS applications. If you omit this parameter, the default is Web."""


class AppmonitorRequestDict(TypedDict):
    name: str
    domain: NotRequired[str]
    domain_list: NotRequired[list[str]]
    tags: NotRequired[dict[str, str]]
    app_monitor_configuration: NotRequired[AppMonitorConfigurationDict]
    cw_log_enabled: NotRequired[bool]
    custom_events: NotRequired[CustomEventsDict]
    deobfuscation_configuration: NotRequired[DeobfuscationConfigurationDict]
    platform: NotRequired[str]
