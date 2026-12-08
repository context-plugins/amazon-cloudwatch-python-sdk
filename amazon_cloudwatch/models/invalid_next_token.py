from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidNextToken(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidNextTokenDict(TypedDict):
    message: NotRequired[str]
