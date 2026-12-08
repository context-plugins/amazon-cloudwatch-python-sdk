from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateApplicationRequest(SdkBaseModel):
    resource_group_name: str = Field(alias="ResourceGroupName")
    """The name of the resource group."""

    ops_center_enabled: Optional[bool] = Field(default=UNSET, alias="OpsCenterEnabled")
    """When set to true, creates opsItems for any problems detected on an application."""

    cwe_monitor_enabled: Optional[bool] = Field(default=UNSET, alias="CWEMonitorEnabled")
    """Indicates whether Application Insights can listen to CloudWatch events for the application resources, such as
    instance terminated, failed deployment, and others."""

    ops_item_sns_topic_arn: Optional[str] = Field(default=UNSET, alias="OpsItemSNSTopicArn")
    """The SNS topic provided to Application Insights that is associated to the created opsItem. Allows you to receive
    notifications for updates to the opsItem."""

    sns_notification_arn: Optional[str] = Field(default=UNSET, alias="SNSNotificationArn")
    """The SNS topic ARN. Allows you to receive SNS notifications for updates and issues with an application."""

    remove_sns_topic: Optional[bool] = Field(default=UNSET, alias="RemoveSNSTopic")
    """Disassociates the SNS topic from the opsItem created for detected problems."""

    auto_config_enabled: Optional[bool] = Field(default=UNSET, alias="AutoConfigEnabled")
    """Turns auto-configuration on or off."""

    attach_missing_permission: Optional[bool] = Field(default=UNSET, alias="AttachMissingPermission")
    """If set to true, the managed policies for SSM and CW will be attached to the instance roles if they are
    missing."""


class UpdateApplicationRequestDict(TypedDict):
    resource_group_name: str
    ops_center_enabled: NotRequired[bool]
    cwe_monitor_enabled: NotRequired[bool]
    ops_item_sns_topic_arn: NotRequired[str]
    sns_notification_arn: NotRequired[str]
    remove_sns_topic: NotRequired[bool]
    auto_config_enabled: NotRequired[bool]
    attach_missing_permission: NotRequired[bool]
