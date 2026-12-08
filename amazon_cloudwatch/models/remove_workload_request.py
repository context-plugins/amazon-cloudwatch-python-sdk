from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveWorkloadRequest(SdkBaseModel):
    resource_group_name: str = Field(alias="ResourceGroupName")
    """The name of the resource group."""

    component_name: str = Field(alias="ComponentName")
    """The name of the component."""

    workload_id: str = Field(alias="WorkloadId")
    """The ID of the workload."""


class RemoveWorkloadRequestDict(TypedDict):
    resource_group_name: str
    component_name: str
    workload_id: str
