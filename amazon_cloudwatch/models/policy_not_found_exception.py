from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PolicyNotFoundException(SdkBaseModel):
    message: str


class PolicyNotFoundExceptionDict(TypedDict):
    message: str
