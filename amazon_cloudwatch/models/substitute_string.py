from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .substitute_string_entry import SubstituteStringEntry, SubstituteStringEntryDict


class SubstituteString(SdkBaseModel):
    entries: list[SubstituteStringEntry]
    """An array of objects, where each object contains the information about one key to match and replace."""


class SubstituteStringDict(TypedDict):
    entries: list[SubstituteStringEntryDict]
