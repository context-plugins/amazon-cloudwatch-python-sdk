from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpperCaseString(SdkBaseModel):
    with_keys: list[str] = Field(alias="withKeys")
    """The array of containing the keys of the field to convert to uppercase."""


class UpperCaseStringDict(TypedDict):
    with_keys: list[str]
