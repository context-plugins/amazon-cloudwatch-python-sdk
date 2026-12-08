from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RumServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str


class RumServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
