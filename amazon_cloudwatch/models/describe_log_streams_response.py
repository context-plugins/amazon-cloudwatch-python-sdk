from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_stream import LogStream, LogStreamDict


class DescribeLogStreamsResponse(SdkBaseModel):
    log_streams: Optional[list[LogStream]] = Field(default=UNSET, alias="logStreams")
    """The log streams."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeLogStreamsResponseDict(TypedDict):
    log_streams: NotRequired[list[LogStreamDict]]
    next_token: NotRequired[str]
