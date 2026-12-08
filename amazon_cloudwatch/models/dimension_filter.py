from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DimensionFilter(SdkBaseModel):
    name: str = Field(alias="Name")
    """The dimension name to be matched."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the dimension to be matched."""


class DimensionFilterDict(TypedDict):
    name: str
    value: NotRequired[str]
