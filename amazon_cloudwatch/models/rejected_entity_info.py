from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.error_type import ErrorTypeOrStr


class RejectedEntityInfo(SdkBaseModel):
    error_type: ErrorTypeOrStr = Field(alias="errorType")
    """The type of error that caused the rejection of the entity when calling PutLogEvents."""


class RejectedEntityInfoDict(TypedDict):
    error_type: ErrorTypeOrStr
