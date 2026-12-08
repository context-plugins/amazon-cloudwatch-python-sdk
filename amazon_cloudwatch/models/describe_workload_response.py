from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workload_configuration import WorkloadConfiguration, WorkloadConfigurationDict


class DescribeWorkloadResponse(SdkBaseModel):
    workload_id: Optional[str] = Field(default=UNSET, alias="WorkloadId")
    """The ID of the workload."""

    workload_remarks: Optional[str] = Field(default=UNSET, alias="WorkloadRemarks")
    """If logging is supported for the resource type, shows whether the component has configured logs to be
    monitored."""

    workload_configuration: Optional[WorkloadConfiguration] = Field(default=UNSET, alias="WorkloadConfiguration")


class DescribeWorkloadResponseDict(TypedDict):
    workload_id: NotRequired[str]
    workload_remarks: NotRequired[str]
    workload_configuration: NotRequired[WorkloadConfigurationDict]
