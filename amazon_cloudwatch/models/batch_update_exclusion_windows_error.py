from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchUpdateExclusionWindowsError(SdkBaseModel):
    slo_id: str = Field(alias="SloId")
    """The SLO ID in the error."""

    error_code: str = Field(alias="ErrorCode")
    """The error code."""

    error_message: str = Field(alias="ErrorMessage")
    """The error message."""


class BatchUpdateExclusionWindowsErrorDict(TypedDict):
    slo_id: str
    error_code: str
    error_message: str
