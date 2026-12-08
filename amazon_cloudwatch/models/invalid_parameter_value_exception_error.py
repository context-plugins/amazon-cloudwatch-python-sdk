from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidParameterValueExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidParameterValueExceptionErrorDict(TypedDict):
    message: NotRequired[str]
