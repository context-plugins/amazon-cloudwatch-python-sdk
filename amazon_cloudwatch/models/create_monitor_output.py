from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateMonitorOutput(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the monitor."""

    status: str = Field(alias="Status")
    """The status of a monitor."""


class CreateMonitorOutputDict(TypedDict):
    arn: str
    status: str
