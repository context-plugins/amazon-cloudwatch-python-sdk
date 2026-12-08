from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.index_category_field_index import IndexCategoryFieldIndexOrStr
from .enums.type_field_index import TypeFieldIndexOrStr


class FieldIndex(SdkBaseModel):
    log_group_identifier: Optional[str] = Field(default=UNSET, alias="logGroupIdentifier")
    """If this field index appears in an index policy that applies only to a single log group, the ARN of that log group
    is displayed here."""

    field_index_name: Optional[str] = Field(default=UNSET, alias="fieldIndexName")
    """The string that this field index matches."""

    last_scan_time: Optional[int] = Field(default=UNSET, alias="lastScanTime")
    """The most recent time that CloudWatch Logs scanned ingested log events to search for this field index to improve
    the speed of future CloudWatch Logs Insights queries that search for this field index."""

    first_event_time: Optional[int] = Field(default=UNSET, alias="firstEventTime")
    """The time and date of the earliest log event that matches this field index, after the index policy that contains
    it was created."""

    last_event_time: Optional[int] = Field(default=UNSET, alias="lastEventTime")
    """The time and date of the most recent log event that matches this field index."""

    type_: Optional[TypeFieldIndexOrStr] = Field(default=UNSET, alias="type")
    """The type of index. Specify FACET for facet-based indexing or FIELD_INDEX for field-based indexing. This
    determines how the field is indexed and can be queried."""

    index_category: Optional[IndexCategoryFieldIndexOrStr] = Field(default=UNSET, alias="indexCategory")
    """The category of the field index: DEFAULT: Fields that CloudWatch Logs indexes by default. Examples include
    @logStream and @data_format. CUSTOM: Fields that you added manually to the field index policy. CloudWatch Logs
    always indexes these fields. These fields count toward the quota of 20 fields for each log group. AUTO: Fields that
    CloudWatch Logs indexes automatically based on your query patterns and usage. These fields do not count toward the
    field index quota. CloudWatch Logs might update these fields based on changes in your query patterns. To keep a
    field indexed permanently, add it to an"""


class FieldIndexDict(TypedDict):
    log_group_identifier: NotRequired[str]
    field_index_name: NotRequired[str]
    last_scan_time: NotRequired[int]
    first_event_time: NotRequired[int]
    last_event_time: NotRequired[int]
    type_: NotRequired[TypeFieldIndexOrStr]
    index_category: NotRequired[IndexCategoryFieldIndexOrStr]
