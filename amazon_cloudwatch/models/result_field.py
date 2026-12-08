from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResultField(SdkBaseModel):
    field: Optional[str] = UNSET
    """The log event field."""

    value: Optional[str] = UNSET
    """The value of this field."""


class ResultFieldDict(TypedDict):
    field: NotRequired[str]
    value: NotRequired[str]
