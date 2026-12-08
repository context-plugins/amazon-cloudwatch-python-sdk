from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDestinationRequest(SdkBaseModel):
    destination_name: str = Field(alias="destinationName")
    """The name of the destination."""


class DeleteDestinationRequestDict(TypedDict):
    destination_name: str
