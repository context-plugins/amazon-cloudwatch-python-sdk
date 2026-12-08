from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteKeys(SdkBaseModel):
    with_keys: list[str] = Field(alias="withKeys")
    """The list of keys to delete."""


class DeleteKeysDict(TypedDict):
    with_keys: list[str]
