from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Network(SdkBaseModel):
    as_name: str = Field(alias="ASName")
    """The name of the internet service provider (ISP) or network (ASN)."""

    as_number: int = Field(alias="ASNumber")
    """The Autonomous System Number (ASN) of the internet provider or network."""


class NetworkDict(TypedDict):
    as_name: str
    as_number: int
