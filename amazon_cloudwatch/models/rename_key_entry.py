from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RenameKeyEntry(SdkBaseModel):
    key: str
    """The key to rename"""

    rename_to: str = Field(alias="renameTo")
    """The string to use for the new key name"""

    overwrite_if_exists: Optional[bool] = Field(default=UNSET, alias="overwriteIfExists")
    """Specifies whether to overwrite the existing value if the destination key already exists. The default is false"""


class RenameKeyEntryDict(TypedDict):
    key: str
    rename_to: str
    overwrite_if_exists: NotRequired[bool]
