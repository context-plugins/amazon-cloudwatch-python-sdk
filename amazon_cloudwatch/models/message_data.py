from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MessageData(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The error code or status code associated with the message."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The message text."""


class MessageDataDict(TypedDict):
    code: NotRequired[str]
    value: NotRequired[str]
