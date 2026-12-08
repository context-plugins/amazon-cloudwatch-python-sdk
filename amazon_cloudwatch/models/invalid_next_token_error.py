from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidNextTokenError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidNextTokenErrorDict(TypedDict):
    message: NotRequired[str]
