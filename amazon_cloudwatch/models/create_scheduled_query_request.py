from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_configuration import DestinationConfiguration, DestinationConfigurationDict
from .enums.query_language_amazon_cloud_watch_scheduled_query_api import (
    QueryLanguageAmazonCloudWatchScheduledQueryApiOrStr,
)
from .enums.state_amazon_cloud_watch_scheduled_query_api import StateAmazonCloudWatchScheduledQueryApiOrStr


class CreateScheduledQueryRequest(SdkBaseModel):
    name: str
    """The name of the scheduled query. The name must be unique within your account and region. Length must be between 1
    and 300 characters."""

    description: Optional[str] = UNSET
    """An optional description for the scheduled query to help identify its purpose and functionality."""

    query_language: QueryLanguageAmazonCloudWatchScheduledQueryApiOrStr = Field(alias="queryLanguage")
    """The query language to use for the scheduled query. Valid values are CWLI, PPL, and SQL."""

    query_string: str = Field(alias="queryString")
    """The query string to execute. This is the same query syntax used in CloudWatch Logs Insights. Maximum length is
    10,000 characters."""

    log_group_identifiers: Optional[list[str]] = Field(default=UNSET, alias="logGroupIdentifiers")
    """An array of log group names or ARNs to query. You can specify between 1 and 50 log groups. Log groups can be
    identified by name or full ARN."""

    schedule_expression: str = Field(alias="scheduleExpression")
    """A cron expression that defines when the scheduled query runs. The expression uses standard cron syntax and
    supports minute-level precision. Maximum length is 256 characters."""

    timezone: Optional[str] = UNSET
    """The timezone for evaluating the schedule expression. This determines when the scheduled query executes relative
    to the specified timezone."""

    start_time_offset: Optional[int] = Field(default=UNSET, alias="startTimeOffset")
    """The time offset in seconds that defines the lookback period for the query. This determines how far back in time
    the query searches from the execution time."""

    end_time_offset: Optional[int] = Field(default=UNSET, alias="endTimeOffset")
    """The time offset in seconds that defines the end of the lookback period for the query. Together with
    startTimeOffset, this determines the time window relative to the execution time over which the query runs."""

    destination_configuration: Optional[DestinationConfiguration] = Field(
        default=UNSET, alias="destinationConfiguration"
    )
    schedule_start_time: Optional[int] = Field(default=UNSET, alias="scheduleStartTime")
    """The start time for the scheduled query in Unix epoch format. The query will not execute before this time."""

    schedule_end_time: Optional[int] = Field(default=UNSET, alias="scheduleEndTime")
    """The end time for the scheduled query in Unix epoch format. The query will stop executing after this time."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The ARN of the IAM role that grants permissions to execute the query and deliver results to the specified
    destination. The role must have permissions to read from the specified log groups and write to the destination."""

    state: Optional[StateAmazonCloudWatchScheduledQueryApiOrStr] = UNSET
    """The initial state of the scheduled query. Valid values are ENABLED and DISABLED. Default is ENABLED."""

    tags: Optional[dict[str, str]] = UNSET
    """Key-value pairs to associate with the scheduled query for resource management and cost allocation."""


class CreateScheduledQueryRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    query_language: QueryLanguageAmazonCloudWatchScheduledQueryApiOrStr
    query_string: str
    log_group_identifiers: NotRequired[list[str]]
    schedule_expression: str
    timezone: NotRequired[str]
    start_time_offset: NotRequired[int]
    end_time_offset: NotRequired[int]
    destination_configuration: NotRequired[DestinationConfigurationDict]
    schedule_start_time: NotRequired[int]
    schedule_end_time: NotRequired[int]
    execution_role_arn: str
    state: NotRequired[StateAmazonCloudWatchScheduledQueryApiOrStr]
    tags: NotRequired[dict[str, str]]
