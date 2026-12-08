from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connection_type import ConnectionTypeOrStr


class Edge(SdkBaseModel):
    source_node_id: Optional[str] = Field(default=UNSET, alias="SourceNodeId")
    """The identifier of the source node in this edge connection."""

    destination_node_id: Optional[str] = Field(default=UNSET, alias="DestinationNodeId")
    """The identifier of the destination node in this edge connection."""

    duration: Optional[float] = Field(default=UNSET, alias="Duration")
    """The duration or latency associated with this connection, if applicable."""

    connection_type: Optional[ConnectionTypeOrStr] = Field(default=UNSET, alias="ConnectionType")
    """The type of connection between the nodes, indicating the nature of the relationship."""


class EdgeDict(TypedDict):
    source_node_id: NotRequired[str]
    destination_node_id: NotRequired[str]
    duration: NotRequired[float]
    connection_type: NotRequired[ConnectionTypeOrStr]
