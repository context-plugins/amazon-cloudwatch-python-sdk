from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceLevelObjectiveBudgetReportError(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the SLO that this error is related to."""

    arn: str = Field(alias="Arn")
    """The ARN of the SLO that this error is related to."""

    error_code: str = Field(alias="ErrorCode")
    """The error code for this error."""

    error_message: str = Field(alias="ErrorMessage")
    """The message for this error."""


class ServiceLevelObjectiveBudgetReportErrorDict(TypedDict):
    name: str
    arn: str
    error_code: str
    error_message: str
