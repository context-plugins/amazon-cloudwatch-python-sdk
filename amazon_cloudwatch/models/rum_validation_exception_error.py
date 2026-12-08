from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RumValidationExceptionError(SdkBaseModel):
    message: str


class RumValidationExceptionErrorDict(TypedDict):
    message: str
