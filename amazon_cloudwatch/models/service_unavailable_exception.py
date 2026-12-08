from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceUnavailableException(SdkBaseModel):
    message: Optional[str] = UNSET


class ServiceUnavailableExceptionDict(TypedDict):
    message: NotRequired[str]
