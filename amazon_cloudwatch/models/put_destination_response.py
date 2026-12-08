from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination import Destination, DestinationDict


class PutDestinationResponse(SdkBaseModel):
    destination: Optional[Destination] = UNSET


class PutDestinationResponseDict(TypedDict):
    destination: NotRequired[DestinationDict]
