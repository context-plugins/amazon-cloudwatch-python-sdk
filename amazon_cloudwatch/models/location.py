from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_location import CodeLocation, CodeLocationDict


class Location(SdkBaseModel):
    """Exactly one member is set."""

    code_location: Optional[CodeLocation] = Field(default=UNSET, alias="CodeLocation")


class LocationDict(TypedDict):
    code_location: NotRequired[CodeLocationDict]
