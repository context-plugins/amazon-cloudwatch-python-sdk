from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """A string that you can use to assign a value. The combination of tag keys and values can help you organize and
    categorize your resources."""

    value: str = Field(alias="Value")
    """The value for the specified tag key."""


class TagModelDict(TypedDict):
    key: str
    value: str
