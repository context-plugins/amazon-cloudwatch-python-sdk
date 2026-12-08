from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApplicationinsightsTag(SdkBaseModel):
    key: str = Field(alias="Key")
    """One part of a key-value pair that defines a tag. The maximum length of a tag key is 128 characters. The minimum
    length is 1 character."""

    value: str = Field(alias="Value")
    """The optional part of a key-value pair that defines a tag. The maximum length of a tag value is 256 characters.
    The minimum length is 0 characters. If you don't want an application to have a specific tag value, don't specify a
    value for this parameter."""


class ApplicationinsightsTagDict(TypedDict):
    key: str
    value: str
