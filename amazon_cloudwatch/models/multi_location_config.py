from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.location_type import LocationTypeOrStr
from .enums.replication_state import ReplicationStateOrStr
from .replica import Replica, ReplicaDict


class MultiLocationConfig(SdkBaseModel):
    location_type: Optional[LocationTypeOrStr] = Field(default=UNSET, alias="LocationType")
    """Indicates whether this canary is the Primary or a Replica in the multi-location configuration."""

    primary_location: Optional[str] = Field(default=UNSET, alias="PrimaryLocation")
    """The Amazon Web Services Region where the primary canary is located."""

    replicas: Optional[list[Replica]] = Field(default=UNSET, alias="Replicas")
    """A list of replicas for this canary. This field is present only for the primary location canary."""

    replication_state: Optional[ReplicationStateOrStr] = Field(default=UNSET, alias="ReplicationState")
    """The overall replication state of the canary across all replica locations. This field is present only for the
    primary location canary. Valid values are InProgress, InSync, and Inconsistent."""


class MultiLocationConfigDict(TypedDict):
    location_type: NotRequired[LocationTypeOrStr]
    primary_location: NotRequired[str]
    replicas: NotRequired[list[ReplicaDict]]
    replication_state: NotRequired[ReplicationStateOrStr]
