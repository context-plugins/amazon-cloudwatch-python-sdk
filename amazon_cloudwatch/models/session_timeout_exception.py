from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionTimeoutException(SdkBaseModel):
    message: Optional[str] = UNSET


class SessionTimeoutExceptionDict(TypedDict):
    message: NotRequired[str]
