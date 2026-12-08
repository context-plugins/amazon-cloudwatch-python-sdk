from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .move_key_entry import MoveKeyEntry, MoveKeyEntryDict


class MoveKeys(SdkBaseModel):
    entries: list[MoveKeyEntry]
    """An array of objects, where each object contains the information about one key to move."""


class MoveKeysDict(TypedDict):
    entries: list[MoveKeyEntryDict]
