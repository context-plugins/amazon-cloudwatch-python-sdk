from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RumAccessDeniedException(SdkBaseModel):
    message: str


class RumAccessDeniedExceptionDict(TypedDict):
    message: str
