from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidParameterCombinationException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidParameterCombinationExceptionDict(TypedDict):
    message: NotRequired[str]
