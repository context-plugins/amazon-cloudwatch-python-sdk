from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartLiveTailRequest(SdkBaseModel):
    log_group_identifiers: list[str] = Field(alias="logGroupIdentifiers")
    """An array where each item in the array is a log group to include in the Live Tail session. Specify each log group
    by its ARN. If you specify an ARN, the ARN can't end with an asterisk (*). You can include up to 10 log groups."""

    log_stream_names: Optional[list[str]] = Field(default=UNSET, alias="logStreamNames")
    """If you specify this parameter, then only log events in the log streams that you specify here are included in the
    Live Tail session. If you specify this field, you can't also specify the logStreamNamePrefixes field. You can
    specify this parameter only if you specify only one log group in logGroupIdentifiers."""

    log_stream_name_prefixes: Optional[list[str]] = Field(default=UNSET, alias="logStreamNamePrefixes")
    """If you specify this parameter, then only log events in the log streams that have names that start with the
    prefixes that you specify here are included in the Live Tail session. If you specify this field, you can't also
    specify the logStreamNames field. You can specify this parameter only if you specify only one log group in
    logGroupIdentifiers."""

    log_event_filter_pattern: Optional[str] = Field(default=UNSET, alias="logEventFilterPattern")
    """An optional pattern to use to filter the results to include only log events that match the pattern. For example,
    a filter pattern of error 404 causes only log events that include both error and 404 to be included in the Live Tail
    stream. Regular expression filter patterns are supported. For more information about filter pattern syntax, see
    Filter and Pattern Syntax."""


class StartLiveTailRequestDict(TypedDict):
    log_group_identifiers: list[str]
    log_stream_names: NotRequired[list[str]]
    log_stream_name_prefixes: NotRequired[list[str]]
    log_event_filter_pattern: NotRequired[str]
