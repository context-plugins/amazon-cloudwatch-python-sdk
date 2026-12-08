from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tier_describe_component_configuration_response import TierDescribeComponentConfigurationResponseOrStr


class DescribeComponentConfigurationResponse(SdkBaseModel):
    monitor: Optional[bool] = Field(default=UNSET, alias="Monitor")
    """Indicates whether the application component is monitored."""

    tier: Optional[TierDescribeComponentConfigurationResponseOrStr] = Field(default=UNSET, alias="Tier")
    """The tier of the application component. Supported tiers include DOT_NET_CORE, DOT_NET_WORKER, DOT_NET_WEB,
    SQL_SERVER, and DEFAULT"""

    component_configuration: Optional[str] = Field(default=UNSET, alias="ComponentConfiguration")
    """The configuration settings of the component. The value is the escaped JSON of the configuration."""


class DescribeComponentConfigurationResponseDict(TypedDict):
    monitor: NotRequired[bool]
    tier: NotRequired[TierDescribeComponentConfigurationResponseOrStr]
    component_configuration: NotRequired[str]
