from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_configuration import DestinationConfiguration, DestinationConfigurationDict
from .enums.query_language_update_scheduled_query_request import QueryLanguageUpdateScheduledQueryRequestOrStr
from .enums.state_update_scheduled_query_request import StateUpdateScheduledQueryRequestOrStr


class UpdateScheduledQueryRequest(SdkBaseModel):
    identifier: str
    """The ARN or name of the scheduled query to update."""

    description: Optional[str] = UNSET
    """An updated description for the scheduled query."""

    query_language: QueryLanguageUpdateScheduledQueryRequestOrStr = Field(alias="queryLanguage")
    """The updated query language for the scheduled query."""

    query_string: str = Field(alias="queryString")
    """The updated query string to execute."""

    log_group_identifiers: Optional[list[str]] = Field(default=UNSET, alias="logGroupIdentifiers")
    """The updated array of log group names or ARNs to query."""

    schedule_expression: str = Field(alias="scheduleExpression")
    """The updated cron expression that defines when the scheduled query runs."""

    timezone: Optional[str] = UNSET
    """The updated timezone for evaluating the schedule expression."""

    start_time_offset: Optional[int] = Field(default=UNSET, alias="startTimeOffset")
    """The updated time offset in seconds that defines the lookback period for the query."""

    end_time_offset: Optional[int] = Field(default=UNSET, alias="endTimeOffset")
    """The updated time offset in seconds that defines the end of the lookback period for the query."""

    destination_configuration: Optional[DestinationConfiguration] = Field(
        default=UNSET, alias="destinationConfiguration"
    )
    schedule_start_time: Optional[int] = Field(default=UNSET, alias="scheduleStartTime")
    """The updated start time for the scheduled query in Unix epoch format."""

    schedule_end_time: Optional[int] = Field(default=UNSET, alias="scheduleEndTime")
    """The updated end time for the scheduled query in Unix epoch format."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The updated ARN of the IAM role that grants permissions to execute the query and deliver results."""

    state: Optional[StateUpdateScheduledQueryRequestOrStr] = UNSET
    """The updated state of the scheduled query."""


class UpdateScheduledQueryRequestDict(TypedDict):
    identifier: str
    description: NotRequired[str]
    query_language: QueryLanguageUpdateScheduledQueryRequestOrStr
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
    state: NotRequired[StateUpdateScheduledQueryRequestOrStr]
