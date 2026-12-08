from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LimitExceededFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class LimitExceededFaultErrorDict(TypedDict):
    message: NotRequired[str]
