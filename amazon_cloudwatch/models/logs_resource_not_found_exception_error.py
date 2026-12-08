from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LogsResourceNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class LogsResourceNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
