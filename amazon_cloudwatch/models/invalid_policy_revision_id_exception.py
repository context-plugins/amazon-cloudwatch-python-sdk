from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvalidPolicyRevisionIdException(SdkBaseModel):
    message: str


class InvalidPolicyRevisionIdExceptionDict(TypedDict):
    message: str
