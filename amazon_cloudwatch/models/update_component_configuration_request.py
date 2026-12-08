from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tier_amazon_cloud_watch_operations_api import TierAmazonCloudWatchOperationsApiOrStr


class UpdateComponentConfigurationRequest(SdkBaseModel):
    resource_group_name: str = Field(alias="ResourceGroupName")
    """The name of the resource group."""

    component_name: str = Field(alias="ComponentName")
    """The name of the component."""

    monitor: Optional[bool] = Field(default=UNSET, alias="Monitor")
    """Indicates whether the application component is monitored."""

    tier: Optional[TierAmazonCloudWatchOperationsApiOrStr] = Field(default=UNSET, alias="Tier")
    """The tier of the application component."""

    component_configuration: Optional[str] = Field(default=UNSET, alias="ComponentConfiguration")
    """The configuration settings of the component. The value is the escaped JSON of the configuration. For more
    information about the JSON format, see Working with JSON. You can send a request to
    DescribeComponentConfigurationRecommendation to see the recommended configuration for a component. For the complete
    format of the component configuration file, see Component Configuration."""

    auto_config_enabled: Optional[bool] = Field(default=UNSET, alias="AutoConfigEnabled")
    """Automatically configures the component by applying the recommended configurations."""


class UpdateComponentConfigurationRequestDict(TypedDict):
    resource_group_name: str
    component_name: str
    monitor: NotRequired[bool]
    tier: NotRequired[TierAmazonCloudWatchOperationsApiOrStr]
    component_configuration: NotRequired[str]
    auto_config_enabled: NotRequired[bool]
