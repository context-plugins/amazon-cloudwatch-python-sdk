from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternetmonitorResourceNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InternetmonitorResourceNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
