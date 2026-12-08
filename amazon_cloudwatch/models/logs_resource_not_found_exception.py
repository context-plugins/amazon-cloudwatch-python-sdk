from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LogsResourceNotFoundException(SdkBaseModel):
    message: Optional[str] = UNSET


class LogsResourceNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
