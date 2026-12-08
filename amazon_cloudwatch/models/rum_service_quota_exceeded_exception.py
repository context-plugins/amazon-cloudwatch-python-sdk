from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RumServiceQuotaExceededException(SdkBaseModel):
    message: str


class RumServiceQuotaExceededExceptionDict(TypedDict):
    message: str
