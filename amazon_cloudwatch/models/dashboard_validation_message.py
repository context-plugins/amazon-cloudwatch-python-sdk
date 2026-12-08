from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DashboardValidationMessage(SdkBaseModel):
    data_path: Optional[str] = Field(default=UNSET, alias="DataPath")
    """The data path related to the message."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message describing the error or warning."""


class DashboardValidationMessageDict(TypedDict):
    data_path: NotRequired[str]
    message: NotRequired[str]
