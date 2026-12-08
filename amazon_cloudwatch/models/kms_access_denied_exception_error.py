from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KmsAccessDeniedExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")


class KmsAccessDeniedExceptionErrorDict(TypedDict):
    message: str
