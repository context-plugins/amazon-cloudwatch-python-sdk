from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CopyValueEntry(SdkBaseModel):
    source: str
    """The key to copy."""

    target: str
    """The key of the field to copy the value to."""

    overwrite_if_exists: Optional[bool] = Field(default=UNSET, alias="overwriteIfExists")
    """Specifies whether to overwrite the value if the destination key already exists. If you omit this, the default is
    false."""


class CopyValueEntryDict(TypedDict):
    source: str
    target: str
    overwrite_if_exists: NotRequired[bool]
