from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LowerCaseString(SdkBaseModel):
    with_keys: list[str] = Field(alias="withKeys")
    """The array caontaining the keys of the fields to convert to lowercase."""


class LowerCaseStringDict(TypedDict):
    with_keys: list[str]
