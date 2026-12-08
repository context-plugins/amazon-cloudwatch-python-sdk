from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.event_resource_type import EventResourceTypeOrStr
from .enums.event_status import EventStatusOrStr


class ConfigurationEvent(SdkBaseModel):
    resource_group_name: Optional[str] = Field(default=UNSET, alias="ResourceGroupName")
    """The name of the resource group of the application to which the configuration event belongs."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID for the owner of the application to which the configuration event belongs."""

    monitored_resource_arn: Optional[str] = Field(default=UNSET, alias="MonitoredResourceARN")
    """The resource monitored by Application Insights."""

    event_status: Optional[EventStatusOrStr] = Field(default=UNSET, alias="EventStatus")
    """The status of the configuration update event. Possible values include INFO, WARN, and ERROR."""

    event_resource_type: Optional[EventResourceTypeOrStr] = Field(default=UNSET, alias="EventResourceType")
    """The resource type that Application Insights attempted to configure, for example, CLOUDWATCH_ALARM."""

    event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EventTime")
    """The timestamp of the event."""

    event_detail: Optional[str] = Field(default=UNSET, alias="EventDetail")
    """The details of the event in plain text."""

    event_resource_name: Optional[str] = Field(default=UNSET, alias="EventResourceName")
    """The name of the resource Application Insights attempted to configure."""


class ConfigurationEventDict(TypedDict):
    resource_group_name: NotRequired[str]
    account_id: NotRequired[str]
    monitored_resource_arn: NotRequired[str]
    event_status: NotRequired[EventStatusOrStr]
    event_resource_type: NotRequired[EventResourceTypeOrStr]
    event_time: NotRequired[RFC3339DateTime]
    event_detail: NotRequired[str]
    event_resource_name: NotRequired[str]
