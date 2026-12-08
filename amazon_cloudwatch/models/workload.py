from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tier_workload import TierWorkloadOrStr


class Workload(SdkBaseModel):
    workload_id: Optional[str] = Field(default=UNSET, alias="WorkloadId")
    """The ID of the workload."""

    component_name: Optional[str] = Field(default=UNSET, alias="ComponentName")
    """The name of the component."""

    workload_name: Optional[str] = Field(default=UNSET, alias="WorkloadName")
    """The name of the workload."""

    tier: Optional[TierWorkloadOrStr] = Field(default=UNSET, alias="Tier")
    """The tier of the workload."""

    workload_remarks: Optional[str] = Field(default=UNSET, alias="WorkloadRemarks")
    """If logging is supported for the resource type, shows whether the component has configured logs to be
    monitored."""

    missing_workload_config: Optional[bool] = Field(default=UNSET, alias="MissingWorkloadConfig")
    """Indicates whether all of the component configurations required to monitor a workload were provided."""


class WorkloadDict(TypedDict):
    workload_id: NotRequired[str]
    component_name: NotRequired[str]
    workload_name: NotRequired[str]
    tier: NotRequired[TierWorkloadOrStr]
    workload_remarks: NotRequired[str]
    missing_workload_config: NotRequired[bool]
