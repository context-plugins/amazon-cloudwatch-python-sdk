from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SearchedLogStream(SdkBaseModel):
    log_stream_name: Optional[str] = Field(default=UNSET, alias="logStreamName")
    """The name of the log stream."""

    searched_completely: Optional[bool] = Field(default=UNSET, alias="searchedCompletely")
    """Indicates whether all the events in this log stream were searched."""


class SearchedLogStreamDict(TypedDict):
    log_stream_name: NotRequired[str]
    searched_completely: NotRequired[bool]
