from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidOperationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidOperationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
