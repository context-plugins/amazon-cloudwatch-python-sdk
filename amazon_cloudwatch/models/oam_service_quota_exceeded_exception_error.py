from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OamServiceQuotaExceededExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    amzn_error_type: Optional[str] = Field(default=UNSET, alias="amznErrorType")
    """The name of the exception."""


class OamServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    amzn_error_type: NotRequired[str]
