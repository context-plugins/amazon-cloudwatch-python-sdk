from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetLogRecordRequest(SdkBaseModel):
    log_record_pointer: str = Field(alias="logRecordPointer")
    """The pointer corresponding to the log event record you want to retrieve. You get this from the response of a
    GetQueryResults operation. In that response, the value of the @ptr field for a log event is the value to use as
    logRecordPointer to retrieve that complete log event record."""

    unmask: Optional[bool] = UNSET
    """Specify true to display the log event fields with all sensitive data unmasked and visible. The default is false.
    To use this operation with this parameter, you must be signed into an account with the logs:Unmask permission."""


class GetLogRecordRequestDict(TypedDict):
    log_record_pointer: str
    unmask: NotRequired[bool]
