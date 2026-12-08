from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .copy_value_entry import CopyValueEntry, CopyValueEntryDict


class CopyValue(SdkBaseModel):
    entries: list[CopyValueEntry]
    """An array of CopyValueEntry objects, where each object contains the information about one field value to copy."""


class CopyValueDict(TypedDict):
    entries: list[CopyValueEntryDict]
