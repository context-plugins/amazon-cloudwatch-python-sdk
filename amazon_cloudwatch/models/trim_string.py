from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TrimString(SdkBaseModel):
    with_keys: list[str] = Field(alias="withKeys")
    """The array containing the keys of the fields to trim."""


class TrimStringDict(TypedDict):
    with_keys: list[str]
