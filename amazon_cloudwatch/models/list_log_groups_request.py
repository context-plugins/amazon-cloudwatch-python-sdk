from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_filter import DataSourceFilter, DataSourceFilterDict
from .enums.log_group_class_list_log_groups_request import LogGroupClassListLogGroupsRequestOrStr
from .tag_filter import TagFilter, TagFilterDict


class ListLogGroupsRequest(SdkBaseModel):
    log_group_name_pattern: Optional[str] = Field(default=UNSET, alias="logGroupNamePattern")
    """Use this parameter to limit the returned log groups to only those with names that match the pattern that you
    specify. This parameter is a regular expression that can match prefixes and substrings, and supports wildcard
    matching and matching multiple patterns, as in the following examples. Use ^ to match log group names by prefix. For
    a substring match, specify the string to match. All matches are case sensitive To match multiple patterns, separate
    them with a | as in the example ^/aws/lambda|discovery You can specify as many as five different regular expression
    patterns in this field, each of"""

    log_group_class: Optional[LogGroupClassListLogGroupsRequestOrStr] = Field(default=UNSET, alias="logGroupClass")
    """Use this parameter to limit the results to only those log groups in the specified log group class. If you omit
    this parameter, log groups of all classes can be returned."""

    include_linked_accounts: Optional[bool] = Field(default=UNSET, alias="includeLinkedAccounts")
    """If you are using a monitoring account, set this to true to have the operation return log groups in the accounts
    listed in accountIdentifiers. If this parameter is set to true and accountIdentifiers contains a null value, the
    operation returns all log groups in the monitoring account and all log groups in all source accounts that are linked
    to the monitoring account. The default for this parameter is false."""

    account_identifiers: Optional[list[str]] = Field(default=UNSET, alias="accountIdentifiers")
    """When includeLinkedAccounts is set to true, use this parameter to specify the list of accounts to search. You can
    specify as many as 20 account IDs in the array."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    limit: Optional[int] = UNSET
    """The maximum number of log groups to return. If you omit this parameter, the default is up to 50 log groups."""

    data_sources: Optional[list[DataSourceFilter]] = Field(default=UNSET, alias="dataSources")
    """An array of data source filters to filter log groups by their associated data sources. You can filter by data
    source name, type, or both. Multiple filters within the same dimension are combined with OR logic, while filters
    across different dimensions are combined with AND logic."""

    field_index_names: Optional[list[str]] = Field(default=UNSET, alias="fieldIndexNames")
    """An array of field index names to filter log groups that have specific field indexes. Only log groups containing
    all specified field indexes are returned. You can specify 1 to 20 field index names, each with 1 to 512
    characters."""

    log_group_tags: Optional[list[TagFilter]] = Field(default=UNSET, alias="logGroupTags")
    """An array of tag filters to return only log groups that have specific tags. Multiple filters are combined with AND
    logic."""


class ListLogGroupsRequestDict(TypedDict):
    log_group_name_pattern: NotRequired[str]
    log_group_class: NotRequired[LogGroupClassListLogGroupsRequestOrStr]
    include_linked_accounts: NotRequired[bool]
    account_identifiers: NotRequired[list[str]]
    next_token: NotRequired[str]
    limit: NotRequired[int]
    data_sources: NotRequired[list[DataSourceFilterDict]]
    field_index_names: NotRequired[list[str]]
    log_group_tags: NotRequired[list[TagFilterDict]]
