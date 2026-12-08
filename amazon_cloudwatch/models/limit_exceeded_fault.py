from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LimitExceededFault(SdkBaseModel):
    message: Optional[str] = UNSET


class LimitExceededFaultDict(TypedDict):
    message: NotRequired[str]
