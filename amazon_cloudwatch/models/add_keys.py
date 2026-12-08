from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .add_key_entry import AddKeyEntry, AddKeyEntryDict


class AddKeys(SdkBaseModel):
    entries: list[AddKeyEntry]
    """An array of objects, where each object contains the information about one key to add to the log event."""


class AddKeysDict(TypedDict):
    entries: list[AddKeyEntryDict]
