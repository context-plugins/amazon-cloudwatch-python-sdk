from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .canary import Canary, CanaryDict


class CreateCanaryResponse(SdkBaseModel):
    canary: Optional[Canary] = Field(default=UNSET, alias="Canary")


class CreateCanaryResponseDict(TypedDict):
    canary: NotRequired[CanaryDict]
