from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SplitStringEntry(SdkBaseModel):
    source: str
    """The key of the field to split."""

    delimiter: str
    """The separator characters to split the string entry on."""


class SplitStringEntryDict(TypedDict):
    source: str
    delimiter: str
