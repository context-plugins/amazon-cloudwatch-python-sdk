from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.recommendation_type import RecommendationTypeOrStr
from .enums.tier_amazon_cloud_watch_operations_api import TierAmazonCloudWatchOperationsApiOrStr


class DescribeComponentConfigurationRecommendationRequest(SdkBaseModel):
    resource_group_name: str = Field(alias="ResourceGroupName")
    """The name of the resource group."""

    component_name: str = Field(alias="ComponentName")
    """The name of the component."""

    tier: TierAmazonCloudWatchOperationsApiOrStr = Field(alias="Tier")
    """The tier of the application component."""

    workload_name: Optional[str] = Field(default=UNSET, alias="WorkloadName")
    """The name of the workload. The name of the workload is required when the tier of the application component is
    SAP_ASE_SINGLE_NODE or SAP_ASE_HIGH_AVAILABILITY."""

    recommendation_type: Optional[RecommendationTypeOrStr] = Field(default=UNSET, alias="RecommendationType")
    """The recommended configuration type."""


class DescribeComponentConfigurationRecommendationRequestDict(TypedDict):
    resource_group_name: str
    component_name: str
    tier: TierAmazonCloudWatchOperationsApiOrStr
    workload_name: NotRequired[str]
    recommendation_type: NotRequired[RecommendationTypeOrStr]
