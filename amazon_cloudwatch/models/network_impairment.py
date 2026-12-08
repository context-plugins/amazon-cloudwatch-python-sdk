from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .network import Network, NetworkDict


class NetworkImpairment(SdkBaseModel):
    networks: list[Network] = Field(alias="Networks")
    """The networks that could be impacted by a network impairment event."""

    as_path: list[Network] = Field(alias="AsPath")
    """The combination of the Autonomous System Number (ASN) of the network and the name of the network."""

    network_event_type: str = Field(alias="NetworkEventType")
    """The type of network impairment."""


class NetworkImpairmentDict(TypedDict):
    networks: list[NetworkDict]
    as_path: list[NetworkDict]
    network_event_type: str
