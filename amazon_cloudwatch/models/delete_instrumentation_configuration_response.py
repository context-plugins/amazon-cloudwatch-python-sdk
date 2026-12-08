from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteInstrumentationConfigurationResponse(SdkBaseModel):
    deletion_status: Literal["DELETED"] = Field(default="DELETED", alias="DeletionStatus")
    """The result of the delete request. The value is DELETED when the configuration has been removed."""


class DeleteInstrumentationConfigurationResponseDict(TypedDict):
    deletion_status: Literal["DELETED"]
