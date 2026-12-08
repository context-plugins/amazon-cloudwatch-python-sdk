from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .workload_configuration import WorkloadConfiguration, WorkloadConfigurationDict


class AddWorkloadRequest(SdkBaseModel):
    resource_group_name: str = Field(alias="ResourceGroupName")
    """The name of the resource group."""

    component_name: str = Field(alias="ComponentName")
    """The name of the component."""

    workload_configuration: WorkloadConfiguration = Field(alias="WorkloadConfiguration")


class AddWorkloadRequestDict(TypedDict):
    resource_group_name: str
    component_name: str
    workload_configuration: WorkloadConfigurationDict
