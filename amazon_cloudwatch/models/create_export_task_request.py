from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateExportTaskRequest(SdkBaseModel):
    task_name: Optional[str] = Field(default=UNSET, alias="taskName")
    """The name of the export task."""

    log_group_name: str = Field(alias="logGroupName")
    """The name of the log group."""

    log_stream_name_prefix: Optional[str] = Field(default=UNSET, alias="logStreamNamePrefix")
    """Export only log streams that match the provided prefix. If you don't specify a value, no prefix filter is
    applied."""

    from_: int = Field(alias="from")
    """The start time of the range for the request, expressed as the number of milliseconds after Jan 1, 1970 00:00:00
    UTC. Events with a timestamp earlier than this time are not exported."""

    to: int
    """The end time of the range for the request, expressed as the number of milliseconds after Jan 1, 1970 00:00:00
    UTC. Events with a timestamp later than this time are not exported. You must specify a time that is not earlier than
    when this log group was created."""

    destination: str
    """The name of S3 bucket for the exported log data. The bucket must be in the same Amazon Web Services Region."""

    destination_prefix: Optional[str] = Field(default=UNSET, alias="destinationPrefix")
    """The prefix used as the start of the key for every object exported. If you don't specify a value, the default is
    exportedlogs. The length of this parameter must comply with the S3 object key name length limits. The object key
    name is a sequence of Unicode characters with UTF-8 encoding, and can be up to 1,024 bytes."""


class CreateExportTaskRequestDict(TypedDict):
    task_name: NotRequired[str]
    log_group_name: str
    log_stream_name_prefix: NotRequired[str]
    from_: int
    to: int
    destination: str
    destination_prefix: NotRequired[str]
