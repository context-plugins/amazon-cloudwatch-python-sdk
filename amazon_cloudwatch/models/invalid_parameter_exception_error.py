from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidParameterExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidParameterExceptionErrorDict(TypedDict):
    message: NotRequired[str]
