from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .edge import Edge, EdgeDict
from .node import Node, NodeDict


class DependencyGraph(SdkBaseModel):
    nodes: Optional[list[Node]] = Field(default=UNSET, alias="Nodes")
    """An array of nodes representing the services, resources, or other entities in the dependency graph."""

    edges: Optional[list[Edge]] = Field(default=UNSET, alias="Edges")
    """An array of edges representing the connections and relationships between the nodes in the dependency graph."""


class DependencyGraphDict(TypedDict):
    nodes: NotRequired[list[NodeDict]]
    edges: NotRequired[list[EdgeDict]]
