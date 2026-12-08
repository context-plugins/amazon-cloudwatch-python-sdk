from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvalidPolicyRevisionIdExceptionError(SdkBaseModel):
    message: str


class InvalidPolicyRevisionIdExceptionErrorDict(TypedDict):
    message: str
