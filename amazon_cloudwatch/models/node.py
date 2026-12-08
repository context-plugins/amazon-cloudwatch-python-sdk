from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Node(SdkBaseModel):
    key_attributes: dict[str, str] = Field(alias="KeyAttributes")
    """The key attributes that identify this node, including Type, Name, and Environment information."""

    name: str = Field(alias="Name")
    """The name of the entity represented by this node."""

    node_id: str = Field(alias="NodeId")
    """A unique identifier for this node within the dependency graph."""

    operation: Optional[str] = Field(default=UNSET, alias="Operation")
    """The operation associated with this node, if applicable."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of entity represented by this node, such as Service or Resource."""

    duration: Optional[float] = Field(default=UNSET, alias="Duration")
    """The duration or processing time associated with this node, if applicable."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the entity represented by this node."""


class NodeDict(TypedDict):
    key_attributes: dict[str, str]
    name: str
    node_id: str
    operation: NotRequired[str]
    type_: NotRequired[str]
    duration: NotRequired[float]
    status: NotRequired[str]
