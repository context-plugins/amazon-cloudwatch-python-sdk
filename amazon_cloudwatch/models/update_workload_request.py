from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workload_configuration import WorkloadConfiguration, WorkloadConfigurationDict


class UpdateWorkloadRequest(SdkBaseModel):
    resource_group_name: str = Field(alias="ResourceGroupName")
    """The name of the resource group."""

    component_name: str = Field(alias="ComponentName")
    """The name of the component."""

    workload_id: Optional[str] = Field(default=UNSET, alias="WorkloadId")
    """The ID of the workload."""

    workload_configuration: WorkloadConfiguration = Field(alias="WorkloadConfiguration")


class UpdateWorkloadRequestDict(TypedDict):
    resource_group_name: str
    component_name: str
    workload_id: NotRequired[str]
    workload_configuration: WorkloadConfigurationDict
