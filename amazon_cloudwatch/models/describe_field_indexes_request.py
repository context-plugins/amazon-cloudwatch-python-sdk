from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.index_category import IndexCategoryOrStr


class DescribeFieldIndexesRequest(SdkBaseModel):
    log_group_identifiers: list[str] = Field(alias="logGroupIdentifiers")
    """An array containing the names or ARNs of the log groups that you want to retrieve field indexes for."""

    index_categories: Optional[list[IndexCategoryOrStr]] = Field(default=UNSET, alias="indexCategories")
    """The index categories to return. The following values are supported: DEFAULT: Fields that CloudWatch Logs indexes
    by default. Examples include @logStream and @data_format. CUSTOM: Fields that you added manually to the field index
    policy. CloudWatch Logs always indexes these fields. These fields count toward the quota of 20 fields for each log
    group. AUTO: Fields that CloudWatch Logs indexes automatically based on your query patterns and usage. These fields
    do not count toward the field index quota. CloudWatch Logs might update these fields based on changes in your query
    patterns. To keep a fiel"""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeFieldIndexesRequestDict(TypedDict):
    log_group_identifiers: list[str]
    index_categories: NotRequired[list[IndexCategoryOrStr]]
    next_token: NotRequired[str]
