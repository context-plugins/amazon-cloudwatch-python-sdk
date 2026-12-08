from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_filter import DataSourceFilter, DataSourceFilterDict
from .enums.group_by import GroupByOrStr
from .enums.log_group_class_amazon_cloud_watch_operations_api import LogGroupClassAmazonCloudWatchOperationsApiOrStr


class ListAggregateLogGroupSummariesRequest(SdkBaseModel):
    account_identifiers: Optional[list[str]] = Field(default=UNSET, alias="accountIdentifiers")
    """When includeLinkedAccounts is set to true, use this parameter to specify the list of accounts to search. You can
    specify as many as 20 account IDs in the array."""

    include_linked_accounts: Optional[bool] = Field(default=UNSET, alias="includeLinkedAccounts")
    """If you are using a monitoring account, set this to true to have the operation return log groups in the accounts
    listed in accountIdentifiers. If this parameter is set to true and accountIdentifiers contains a null value, the
    operation returns all log groups in the monitoring account and all log groups in all source accounts that are linked
    to the monitoring account. The default for this parameter is false."""

    log_group_class: Optional[LogGroupClassAmazonCloudWatchOperationsApiOrStr] = Field(
        default=UNSET, alias="logGroupClass"
    )
    """Filters the results by log group class to include only log groups of the specified class."""

    log_group_name_pattern: Optional[str] = Field(default=UNSET, alias="logGroupNamePattern")
    """Use this parameter to limit the returned log groups to only those with names that match the pattern that you
    specify. This parameter is a regular expression that can match prefixes and substrings, and supports wildcard
    matching and matching multiple patterns, as in the following examples. Use ^ to match log group names by prefix. For
    a substring match, specify the string to match. All matches are case sensitive To match multiple patterns, separate
    them with a | as in the example ^/aws/lambda|discovery You can specify as many as five different regular expression
    patterns in this field, each of"""

    data_sources: Optional[list[DataSourceFilter]] = Field(default=UNSET, alias="dataSources")
    """Filters the results by data source characteristics to include only log groups associated with the specified data
    sources."""

    group_by: GroupByOrStr = Field(alias="groupBy")
    """Specifies how to group the log groups in the summary."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    limit: Optional[int] = UNSET
    """The maximum number of aggregated summaries to return. If you omit this parameter, the default is up to 50
    aggregated summaries."""


class ListAggregateLogGroupSummariesRequestDict(TypedDict):
    account_identifiers: NotRequired[list[str]]
    include_linked_accounts: NotRequired[bool]
    log_group_class: NotRequired[LogGroupClassAmazonCloudWatchOperationsApiOrStr]
    log_group_name_pattern: NotRequired[str]
    data_sources: NotRequired[list[DataSourceFilterDict]]
    group_by: GroupByOrStr
    next_token: NotRequired[str]
    limit: NotRequired[int]
