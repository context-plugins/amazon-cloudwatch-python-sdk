from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddKeyEntry(SdkBaseModel):
    key: str
    """The key of the new entry to be added to the log event"""

    value: str
    """The value of the new entry to be added to the log event"""

    overwrite_if_exists: Optional[bool] = Field(default=UNSET, alias="overwriteIfExists")
    """Specifies whether to overwrite the value if the key already exists in the log event. If you omit this, the
    default is false."""


class AddKeyEntryDict(TypedDict):
    key: str
    value: str
    overwrite_if_exists: NotRequired[bool]
