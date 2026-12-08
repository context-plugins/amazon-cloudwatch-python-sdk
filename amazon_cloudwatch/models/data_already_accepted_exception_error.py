from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataAlreadyAcceptedExceptionError(SdkBaseModel):
    expected_sequence_token: Optional[str] = Field(default=UNSET, alias="expectedSequenceToken")
    message: Optional[str] = UNSET


class DataAlreadyAcceptedExceptionErrorDict(TypedDict):
    expected_sequence_token: NotRequired[str]
    message: NotRequired[str]
