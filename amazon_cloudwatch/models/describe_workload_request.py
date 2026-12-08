from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeWorkloadRequest(SdkBaseModel):
    resource_group_name: str = Field(alias="ResourceGroupName")
    """The name of the resource group."""

    component_name: str = Field(alias="ComponentName")
    """The name of the component."""

    workload_id: str = Field(alias="WorkloadId")
    """The ID of the workload."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID for the workload owner."""


class DescribeWorkloadRequestDict(TypedDict):
    resource_group_name: str
    component_name: str
    workload_id: str
    account_id: NotRequired[str]
