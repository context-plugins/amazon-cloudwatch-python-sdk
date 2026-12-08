from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LogsConflictExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class LogsConflictExceptionErrorDict(TypedDict):
    message: NotRequired[str]
