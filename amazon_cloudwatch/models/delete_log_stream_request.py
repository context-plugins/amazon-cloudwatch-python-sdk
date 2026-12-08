from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLogStreamRequest(SdkBaseModel):
    log_group_name: str = Field(alias="logGroupName")
    """The name of the log group."""

    log_stream_name: str = Field(alias="logStreamName")
    """The name of the log stream."""


class DeleteLogStreamRequestDict(TypedDict):
    log_group_name: str
    log_stream_name: str
