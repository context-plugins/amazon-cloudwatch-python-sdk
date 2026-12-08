from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workload_configuration import WorkloadConfiguration, WorkloadConfigurationDict


class UpdateWorkloadResponse(SdkBaseModel):
    workload_id: Optional[str] = Field(default=UNSET, alias="WorkloadId")
    """The ID of the workload."""

    workload_configuration: Optional[WorkloadConfiguration] = Field(default=UNSET, alias="WorkloadConfiguration")


class UpdateWorkloadResponseDict(TypedDict):
    workload_id: NotRequired[str]
    workload_configuration: NotRequired[WorkloadConfigurationDict]
