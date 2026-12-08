from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .applicationinsights_tag import ApplicationinsightsTag, ApplicationinsightsTagDict
from .enums.grouping_type import GroupingTypeOrStr


class CreateApplicationRequest(SdkBaseModel):
    resource_group_name: Optional[str] = Field(default=UNSET, alias="ResourceGroupName")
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
    """The SNS notification topic ARN."""

    tags: Optional[list[ApplicationinsightsTag]] = Field(default=UNSET, alias="Tags")
    """List of tags to add to the application. tag key (Key) and an associated tag value (Value). The maximum length of
    a tag key is 128 characters. The maximum length of a tag value is 256 characters."""

    auto_config_enabled: Optional[bool] = Field(default=UNSET, alias="AutoConfigEnabled")
    """Indicates whether Application Insights automatically configures unmonitored resources in the resource group."""

    auto_create: Optional[bool] = Field(default=UNSET, alias="AutoCreate")
    """Configures all of the resources in the resource group by applying the recommended configurations."""

    grouping_type: Optional[GroupingTypeOrStr] = Field(default=UNSET, alias="GroupingType")
    """Application Insights can create applications based on a resource group or on an account. To create an
    account-based application using all of the resources in the account, set this parameter to ACCOUNT_BASED."""

    attach_missing_permission: Optional[bool] = Field(default=UNSET, alias="AttachMissingPermission")
    """If set to true, the managed policies for SSM and CW will be attached to the instance roles if they are
    missing."""


class CreateApplicationRequestDict(TypedDict):
    resource_group_name: NotRequired[str]
    ops_center_enabled: NotRequired[bool]
    cwe_monitor_enabled: NotRequired[bool]
    ops_item_sns_topic_arn: NotRequired[str]
    sns_notification_arn: NotRequired[str]
    tags: NotRequired[list[ApplicationinsightsTagDict]]
    auto_config_enabled: NotRequired[bool]
    auto_create: NotRequired[bool]
    grouping_type: NotRequired[GroupingTypeOrStr]
    attach_missing_permission: NotRequired[bool]
