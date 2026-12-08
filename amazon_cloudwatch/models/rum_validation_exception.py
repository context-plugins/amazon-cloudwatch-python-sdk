from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RumValidationException(SdkBaseModel):
    message: str


class RumValidationExceptionDict(TypedDict):
    message: str
