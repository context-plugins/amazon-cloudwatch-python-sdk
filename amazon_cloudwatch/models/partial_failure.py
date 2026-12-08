from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PartialFailure(SdkBaseModel):
    failure_resource: Optional[str] = Field(default=UNSET, alias="FailureResource")
    """The specified rule that could not be deleted."""

    exception_type: Optional[str] = Field(default=UNSET, alias="ExceptionType")
    """The type of error."""

    failure_code: Optional[str] = Field(default=UNSET, alias="FailureCode")
    """The code of the error."""

    failure_description: Optional[str] = Field(default=UNSET, alias="FailureDescription")
    """A description of the error."""


class PartialFailureDict(TypedDict):
    failure_resource: NotRequired[str]
    exception_type: NotRequired[str]
    failure_code: NotRequired[str]
    failure_description: NotRequired[str]
