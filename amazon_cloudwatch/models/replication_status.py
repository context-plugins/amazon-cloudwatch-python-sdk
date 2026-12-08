from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_replication_status import StateReplicationStatusOrStr


class ReplicationStatus(SdkBaseModel):
    state: Optional[StateReplicationStatusOrStr] = Field(default=UNSET, alias="State")
    """The replication state of the replica. Valid values are InProgress, InSync, and Inconsistent."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """A description that provides more detail about the current replication state."""

    state_reason_code: Optional[str] = Field(default=UNSET, alias="StateReasonCode")
    """A code that provides more detail about the current replication state."""


class ReplicationStatusDict(TypedDict):
    state: NotRequired[StateReplicationStatusOrStr]
    state_reason: NotRequired[str]
    state_reason_code: NotRequired[str]
