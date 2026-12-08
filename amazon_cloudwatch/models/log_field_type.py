from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_fields_list_item import LogFieldsListItem, LogFieldsListItemDict


class LogFieldType(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The data type of the log field."""

    element: Optional[LogFieldType] = UNSET
    fields: Optional[list[LogFieldsListItem]] = UNSET
    """For complex types, contains the nested field definitions."""


class LogFieldTypeDict(TypedDict):
    type_: NotRequired[str]
    element: NotRequired[LogFieldTypeDict]
    fields: NotRequired[list[LogFieldsListItemDict]]
