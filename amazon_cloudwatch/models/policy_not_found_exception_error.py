from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PolicyNotFoundExceptionError(SdkBaseModel):
    message: str


class PolicyNotFoundExceptionErrorDict(TypedDict):
    message: str
