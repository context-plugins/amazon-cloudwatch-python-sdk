from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schedule_configuration import ScheduleConfiguration, ScheduleConfigurationDict
from .tag_model import TagModel, TagModelDict


class ScheduledQueryConfiguration(SdkBaseModel):
    query_string: str = Field(alias="QueryString")
    """The CloudWatch Logs query to execute on each scheduled run. Length constraints: maximum of 10,000 characters."""

    log_group_identifiers: Optional[list[str]] = Field(default=UNSET, alias="LogGroupIdentifiers")
    """The log groups to query. Each entry can be a log group name or ARN. Use the ARN form when querying log groups in
    a different account (for example, when running cross-account queries from a monitoring account). The list must
    contain between 1 and 50 entries."""

    query_arn: Optional[str] = Field(default=UNSET, alias="QueryARN")
    """The Amazon Resource Name (ARN) of the CloudWatch Logs scheduled query that the alarm uses. This field is
    populated in DescribeAlarms responses."""

    scheduled_query_role_arn: str = Field(alias="ScheduledQueryRoleARN")
    """The Amazon Resource Name (ARN) of the IAM role that CloudWatch assumes when executing the scheduled query against
    the configured log groups."""

    schedule_configuration: ScheduleConfiguration = Field(alias="ScheduleConfiguration")
    aggregation_expression: str = Field(alias="AggregationExpression")
    """The expression that defines how to aggregate query results into one or more scalar values for alarm evaluation.
    For example, count(*) or avg(latency) by host | sort desc. Length constraints: minimum 1 character, maximum 2048
    characters."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs to associate with the underlying scheduled query resource."""


class ScheduledQueryConfigurationDict(TypedDict):
    query_string: str
    log_group_identifiers: NotRequired[list[str]]
    query_arn: NotRequired[str]
    scheduled_query_role_arn: str
    schedule_configuration: ScheduleConfigurationDict
    aggregation_expression: str
    tags: NotRequired[list[TagModelDict]]
