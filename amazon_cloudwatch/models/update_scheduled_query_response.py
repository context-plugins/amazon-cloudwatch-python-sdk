from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_configuration import DestinationConfiguration, DestinationConfigurationDict
from .enums.last_execution_status_update_scheduled_query_response import (
    LastExecutionStatusUpdateScheduledQueryResponseOrStr,
)
from .enums.query_language_update_scheduled_query_response import QueryLanguageUpdateScheduledQueryResponseOrStr
from .enums.schedule_type_update_scheduled_query_response import ScheduleTypeUpdateScheduledQueryResponseOrStr
from .enums.state_update_scheduled_query_response import StateUpdateScheduledQueryResponseOrStr


class UpdateScheduledQueryResponse(SdkBaseModel):
    scheduled_query_arn: Optional[str] = Field(default=UNSET, alias="scheduledQueryArn")
    """The ARN of the updated scheduled query."""

    name: Optional[str] = UNSET
    """The name of the updated scheduled query."""

    description: Optional[str] = UNSET
    """The description of the updated scheduled query."""

    query_language: Optional[QueryLanguageUpdateScheduledQueryResponseOrStr] = Field(
        default=UNSET, alias="queryLanguage"
    )
    """The query language of the updated scheduled query."""

    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    """The query string of the updated scheduled query."""

    log_group_identifiers: Optional[list[str]] = Field(default=UNSET, alias="logGroupIdentifiers")
    """The log groups queried by the updated scheduled query."""

    schedule_expression: Optional[str] = Field(default=UNSET, alias="scheduleExpression")
    """The cron expression of the updated scheduled query."""

    timezone: Optional[str] = UNSET
    """The timezone of the updated scheduled query."""

    start_time_offset: Optional[int] = Field(default=UNSET, alias="startTimeOffset")
    """The time offset of the updated scheduled query."""

    end_time_offset: Optional[int] = Field(default=UNSET, alias="endTimeOffset")
    """The end time offset in seconds of the updated scheduled query."""

    destination_configuration: Optional[DestinationConfiguration] = Field(
        default=UNSET, alias="destinationConfiguration"
    )
    state: Optional[StateUpdateScheduledQueryResponseOrStr] = UNSET
    """The state of the updated scheduled query."""

    schedule_type: Optional[ScheduleTypeUpdateScheduledQueryResponseOrStr] = Field(default=UNSET, alias="scheduleType")
    """The schedule type of the updated scheduled query."""

    last_triggered_time: Optional[int] = Field(default=UNSET, alias="lastTriggeredTime")
    """The timestamp when the updated scheduled query was last executed."""

    last_execution_status: Optional[LastExecutionStatusUpdateScheduledQueryResponseOrStr] = Field(
        default=UNSET, alias="lastExecutionStatus"
    )
    """The status of the most recent execution of the updated scheduled query."""

    schedule_start_time: Optional[int] = Field(default=UNSET, alias="scheduleStartTime")
    """The start time of the updated scheduled query."""

    schedule_end_time: Optional[int] = Field(default=UNSET, alias="scheduleEndTime")
    """The end time of the updated scheduled query."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The execution role ARN of the updated scheduled query."""

    creation_time: Optional[int] = Field(default=UNSET, alias="creationTime")
    """The timestamp when the scheduled query was originally created."""

    last_updated_time: Optional[int] = Field(default=UNSET, alias="lastUpdatedTime")
    """The timestamp when the scheduled query was last updated."""


class UpdateScheduledQueryResponseDict(TypedDict):
    scheduled_query_arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    query_language: NotRequired[QueryLanguageUpdateScheduledQueryResponseOrStr]
    query_string: NotRequired[str]
    log_group_identifiers: NotRequired[list[str]]
    schedule_expression: NotRequired[str]
    timezone: NotRequired[str]
    start_time_offset: NotRequired[int]
    end_time_offset: NotRequired[int]
    destination_configuration: NotRequired[DestinationConfigurationDict]
    state: NotRequired[StateUpdateScheduledQueryResponseOrStr]
    schedule_type: NotRequired[ScheduleTypeUpdateScheduledQueryResponseOrStr]
    last_triggered_time: NotRequired[int]
    last_execution_status: NotRequired[LastExecutionStatusUpdateScheduledQueryResponseOrStr]
    schedule_start_time: NotRequired[int]
    schedule_end_time: NotRequired[int]
    execution_role_arn: NotRequired[str]
    creation_time: NotRequired[int]
    last_updated_time: NotRequired[int]
