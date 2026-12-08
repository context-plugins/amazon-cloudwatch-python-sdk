from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MoveKeyEntry(SdkBaseModel):
    source: str
    """The key to move."""

    target: str
    """The key to move to."""

    overwrite_if_exists: Optional[bool] = Field(default=UNSET, alias="overwriteIfExists")
    """Specifies whether to overwrite the value if the destination key already exists. If you omit this, the default is
    false."""


class MoveKeyEntryDict(TypedDict):
    source: str
    target: str
    overwrite_if_exists: NotRequired[bool]
