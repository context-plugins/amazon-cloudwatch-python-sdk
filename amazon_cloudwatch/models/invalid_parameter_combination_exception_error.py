from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidParameterCombinationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidParameterCombinationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
