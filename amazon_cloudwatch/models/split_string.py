from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .split_string_entry import SplitStringEntry, SplitStringEntryDict


class SplitString(SdkBaseModel):
    entries: list[SplitStringEntry]
    """An array of SplitStringEntry objects, where each object contains the information about one field to split."""


class SplitStringDict(TypedDict):
    entries: list[SplitStringEntryDict]
