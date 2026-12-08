from __future__ import annotations

from typing import TYPE_CHECKING

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel

if TYPE_CHECKING:
    from .log_field_type import LogFieldType, LogFieldTypeDict


class LogFieldsListItem(SdkBaseModel):
    log_field_name: Optional[str] = Field(default=UNSET, alias="logFieldName")
    """The name of the log field."""

    log_field_type: Optional[LogFieldType] = Field(default=UNSET, alias="logFieldType")


class LogFieldsListItemDict(TypedDict):
    log_field_name: NotRequired[str]
    log_field_type: NotRequired[LogFieldTypeDict]
