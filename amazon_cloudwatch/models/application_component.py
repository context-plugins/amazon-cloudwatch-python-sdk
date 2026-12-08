from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.os_type import OsTypeOrStr
from .enums.tier import TierOrStr


class ApplicationComponent(SdkBaseModel):
    component_name: Optional[str] = Field(default=UNSET, alias="ComponentName")
    """The name of the component."""

    component_remarks: Optional[str] = Field(default=UNSET, alias="ComponentRemarks")
    """If logging is supported for the resource type, indicates whether the component has configured logs to be
    monitored."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The resource type. Supported resource types include EC2 instances, Auto Scaling group, Classic ELB, Application
    ELB, and SQS Queue."""

    os_type: Optional[OsTypeOrStr] = Field(default=UNSET, alias="OsType")
    """The operating system of the component."""

    tier: Optional[TierOrStr] = Field(default=UNSET, alias="Tier")
    """The stack tier of the application component."""

    monitor: Optional[bool] = Field(default=UNSET, alias="Monitor")
    """Indicates whether the application component is monitored."""

    detected_workload: Optional[dict[str, str]] = Field(default=UNSET, alias="DetectedWorkload")
    """Workloads detected in the application component."""


class ApplicationComponentDict(TypedDict):
    component_name: NotRequired[str]
    component_remarks: NotRequired[str]
    resource_type: NotRequired[str]
    os_type: NotRequired[OsTypeOrStr]
    tier: NotRequired[TierOrStr]
    monitor: NotRequired[bool]
    detected_workload: NotRequired[dict[str, str]]
