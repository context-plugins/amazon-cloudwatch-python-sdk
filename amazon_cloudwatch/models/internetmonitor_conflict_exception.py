from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternetmonitorConflictException(SdkBaseModel):
    message: Optional[str] = UNSET


class InternetmonitorConflictExceptionDict(TypedDict):
    message: NotRequired[str]
