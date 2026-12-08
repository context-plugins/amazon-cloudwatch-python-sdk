from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternetmonitorThrottlingExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InternetmonitorThrottlingExceptionErrorDict(TypedDict):
    message: NotRequired[str]
