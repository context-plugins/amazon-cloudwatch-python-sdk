from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.canary_state import CanaryStateOrStr
from .replication_status import ReplicationStatus, ReplicationStatusDict
from .vpc_config_output import VpcConfigOutput, VpcConfigOutputDict


class Replica(SdkBaseModel):
    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The Amazon Web Services Region where this replica is located."""

    replication_status: Optional[ReplicationStatus] = Field(default=UNSET, alias="ReplicationStatus")
    canary_state: Optional[CanaryStateOrStr] = Field(default=UNSET, alias="CanaryState")
    """The current state of the canary in this replica location."""

    last_modified: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModified")
    """The date and time that the replica was last modified."""

    vpc_config: Optional[VpcConfigOutput] = Field(default=UNSET, alias="VpcConfig")


class ReplicaDict(TypedDict):
    location: NotRequired[str]
    replication_status: NotRequired[ReplicationStatusDict]
    canary_state: NotRequired[CanaryStateOrStr]
    last_modified: NotRequired[RFC3339DateTime]
    vpc_config: NotRequired[VpcConfigOutputDict]
