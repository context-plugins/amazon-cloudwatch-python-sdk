from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternetmonitorThrottlingException(SdkBaseModel):
    message: Optional[str] = UNSET


class InternetmonitorThrottlingExceptionDict(TypedDict):
    message: NotRequired[str]
