from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rename_key_entry import RenameKeyEntry, RenameKeyEntryDict


class RenameKeys(SdkBaseModel):
    entries: list[RenameKeyEntry]
    """An array of RenameKeyEntry objects, where each object contains the information about a single key to rename."""


class RenameKeysDict(TypedDict):
    entries: list[RenameKeyEntryDict]
