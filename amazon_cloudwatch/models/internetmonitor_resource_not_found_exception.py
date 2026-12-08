from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternetmonitorResourceNotFoundException(SdkBaseModel):
    message: Optional[str] = UNSET


class InternetmonitorResourceNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
