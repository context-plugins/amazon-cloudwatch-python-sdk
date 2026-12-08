from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app_monitor_configuration import AppMonitorConfiguration, AppMonitorConfigurationDict
from .custom_events import CustomEvents, CustomEventsDict
from .data_storage import DataStorage, DataStorageDict
from .deobfuscation_configuration import DeobfuscationConfiguration, DeobfuscationConfigurationDict


class AppMonitor(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the app monitor."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The top-level internet domain name for which your application has administrative authority."""

    domain_list: Optional[list[str]] = Field(default=UNSET, alias="DomainList")
    """List the domain names for which your application has administrative authority."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique ID of this app monitor."""

    created: Optional[str] = Field(default=UNSET, alias="Created")
    """The date and time that this app monitor was created."""

    last_modified: Optional[str] = Field(default=UNSET, alias="LastModified")
    """The date and time of the most recent changes to this app monitor's configuration."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The list of tag keys and values associated with this app monitor."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The current state of the app monitor."""

    app_monitor_configuration: Optional[AppMonitorConfiguration] = Field(default=UNSET, alias="AppMonitorConfiguration")
    data_storage: Optional[DataStorage] = Field(default=UNSET, alias="DataStorage")
    custom_events: Optional[CustomEvents] = Field(default=UNSET, alias="CustomEvents")
    deobfuscation_configuration: Optional[DeobfuscationConfiguration] = Field(
        default=UNSET, alias="DeobfuscationConfiguration"
    )
    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """The platform type for this app monitor. Valid values are Web for web applications , Android for Android
    applications, and iOS for IOS applications."""


class AppMonitorDict(TypedDict):
    name: NotRequired[str]
    domain: NotRequired[str]
    domain_list: NotRequired[list[str]]
    id: NotRequired[str]
    created: NotRequired[str]
    last_modified: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    state: NotRequired[str]
    app_monitor_configuration: NotRequired[AppMonitorConfigurationDict]
    data_storage: NotRequired[DataStorageDict]
    custom_events: NotRequired[CustomEventsDict]
    deobfuscation_configuration: NotRequired[DeobfuscationConfigurationDict]
    platform: NotRequired[str]
