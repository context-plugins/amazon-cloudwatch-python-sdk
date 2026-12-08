from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApplicationSignalsServiceQuotaExceededException(SdkBaseModel):
    message: str = Field(alias="Message")


class ApplicationSignalsServiceQuotaExceededExceptionDict(TypedDict):
    message: str
