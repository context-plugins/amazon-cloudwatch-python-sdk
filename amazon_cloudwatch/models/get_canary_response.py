from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .canary import Canary, CanaryDict


class GetCanaryResponse(SdkBaseModel):
    canary: Optional[Canary] = Field(default=UNSET, alias="Canary")


class GetCanaryResponseDict(TypedDict):
    canary: NotRequired[CanaryDict]
