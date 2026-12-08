from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_group_field import LogGroupField, LogGroupFieldDict


class GetLogGroupFieldsResponse(SdkBaseModel):
    log_group_fields: Optional[list[LogGroupField]] = Field(default=UNSET, alias="logGroupFields")
    """The array of fields found in the query. Each object in the array contains the name of the field, along with the
    percentage of time it appeared in the log events that were queried."""


class GetLogGroupFieldsResponseDict(TypedDict):
    log_group_fields: NotRequired[list[LogGroupFieldDict]]
