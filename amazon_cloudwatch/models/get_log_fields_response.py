from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_fields_list_item import LogFieldsListItem, LogFieldsListItemDict


class GetLogFieldsResponse(SdkBaseModel):
    log_fields: Optional[list[LogFieldsListItem]] = Field(default=UNSET, alias="logFields")
    """The list of log fields for the specified data source, including field names and their data types."""


class GetLogFieldsResponseDict(TypedDict):
    log_fields: NotRequired[list[LogFieldsListItemDict]]
