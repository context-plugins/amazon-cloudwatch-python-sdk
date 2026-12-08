from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.discovery_type import DiscoveryTypeOrStr


class ApplicationInfo(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID for the owner of the application."""

    resource_group_name: Optional[str] = Field(default=UNSET, alias="ResourceGroupName")
    """The name of the resource group used for the application."""

    life_cycle: Optional[str] = Field(default=UNSET, alias="LifeCycle")
    """The lifecycle of the application."""

    ops_item_sns_topic_arn: Optional[str] = Field(default=UNSET, alias="OpsItemSNSTopicArn")
    """The SNS topic provided to Application Insights that is associated to the created opsItems to receive SNS
    notifications for opsItem updates."""

    sns_notification_arn: Optional[str] = Field(default=UNSET, alias="SNSNotificationArn")
    """The SNS topic ARN that is associated with SNS notifications for updates or issues."""

    ops_center_enabled: Optional[bool] = Field(default=UNSET, alias="OpsCenterEnabled")
    """Indicates whether Application Insights will create opsItems for any problem detected by Application Insights for
    an application."""

    cwe_monitor_enabled: Optional[bool] = Field(default=UNSET, alias="CWEMonitorEnabled")
    """Indicates whether Application Insights can listen to CloudWatch events for the application resources, such as
    instance terminated, failed deployment, and others."""

    remarks: Optional[str] = Field(default=UNSET, alias="Remarks")
    """The issues on the user side that block Application Insights from successfully monitoring an application. Example
    remarks include: “Configuring application, detected 1 Errors, 3 Warnings” “Configuring application, detected 1
    Unconfigured Components”"""

    auto_config_enabled: Optional[bool] = Field(default=UNSET, alias="AutoConfigEnabled")
    """Indicates whether auto-configuration is turned on for this application."""

    discovery_type: Optional[DiscoveryTypeOrStr] = Field(default=UNSET, alias="DiscoveryType")
    """The method used by Application Insights to onboard your resources."""

    attach_missing_permission: Optional[bool] = Field(default=UNSET, alias="AttachMissingPermission")
    """If set to true, the managed policies for SSM and CW will be attached to the instance roles if they are
    missing."""


class ApplicationInfoDict(TypedDict):
    account_id: NotRequired[str]
    resource_group_name: NotRequired[str]
    life_cycle: NotRequired[str]
    ops_item_sns_topic_arn: NotRequired[str]
    sns_notification_arn: NotRequired[str]
    ops_center_enabled: NotRequired[bool]
    cwe_monitor_enabled: NotRequired[bool]
    remarks: NotRequired[str]
    auto_config_enabled: NotRequired[bool]
    discovery_type: NotRequired[DiscoveryTypeOrStr]
    attach_missing_permission: NotRequired[bool]
