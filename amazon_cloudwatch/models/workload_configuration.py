from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tier_amazon_cloud_watch_workload_api import TierAmazonCloudWatchWorkloadApiOrStr


class WorkloadConfiguration(SdkBaseModel):
    workload_name: Optional[str] = Field(default=UNSET, alias="WorkloadName")
    """The name of the workload."""

    tier: Optional[TierAmazonCloudWatchWorkloadApiOrStr] = Field(default=UNSET, alias="Tier")
    """The configuration of the workload tier."""

    configuration: Optional[str] = Field(default=UNSET, alias="Configuration")
    """The configuration settings of the workload."""


class WorkloadConfigurationDict(TypedDict):
    workload_name: NotRequired[str]
    tier: NotRequired[TierAmazonCloudWatchWorkloadApiOrStr]
    configuration: NotRequired[str]
