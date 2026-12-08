from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidOperationException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidOperationExceptionDict(TypedDict):
    message: NotRequired[str]
