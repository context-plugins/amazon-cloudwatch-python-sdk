from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OamInvalidParameterExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    amzn_error_type: Optional[str] = Field(default=UNSET, alias="amznErrorType")
    """The name of the exception."""


class OamInvalidParameterExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    amzn_error_type: NotRequired[str]
