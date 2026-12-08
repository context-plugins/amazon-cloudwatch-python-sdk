from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_location import CodeLocation, CodeLocationDict


class LocationIdentifier(SdkBaseModel):
    """Exactly one member is set."""

    code_location: Optional[CodeLocation] = Field(default=UNSET, alias="CodeLocation")
    location_hash: Optional[str] = Field(default=UNSET, alias="LocationHash")
    """The pre-computed location hash (16-character hex string)"""


class LocationIdentifierDict(TypedDict):
    code_location: NotRequired[CodeLocationDict]
    location_hash: NotRequired[str]
