from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryFilter(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of a key to search for. The filter returns only the events that match the Name and Values that you
    specify. Valid values for Name are Browser | Device | Country | Page | OS | EventType | Invert"""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The values of the Name that are to be be included in the returned results."""


class QueryFilterDict(TypedDict):
    name: NotRequired[str]
    values: NotRequired[list[str]]
