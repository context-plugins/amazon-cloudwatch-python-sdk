from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_configuration import DestinationConfiguration, DestinationConfigurationDict
from .enums.last_execution_status import LastExecutionStatusOrStr
from .enums.query_language_get_scheduled_query_response import QueryLanguageGetScheduledQueryResponseOrStr
from .enums.schedule_type import ScheduleTypeOrStr
from .enums.state_variant_cuirjm import StateVariantCuirjmOrStr


class GetScheduledQueryResponse(SdkBaseModel):
    scheduled_query_arn: Optional[str] = Field(default=UNSET, alias="scheduledQueryArn")
    """The ARN of the scheduled query."""

    name: Optional[str] = UNSET
    """The name of the scheduled query."""

    description: Optional[str] = UNSET
    """The description of the scheduled query."""

    query_language: Optional[QueryLanguageGetScheduledQueryResponseOrStr] = Field(default=UNSET, alias="queryLanguage")
    """The query language used by the scheduled query."""

    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    """The query string executed by the scheduled query."""

    log_group_identifiers: Optional[list[str]] = Field(default=UNSET, alias="logGroupIdentifiers")
    """The log groups queried by the scheduled query."""

    schedule_expression: Optional[str] = Field(default=UNSET, alias="scheduleExpression")
    """The cron expression that defines when the scheduled query runs."""

    timezone: Optional[str] = UNSET
    """The timezone used for evaluating the schedule expression."""

    start_time_offset: Optional[int] = Field(default=UNSET, alias="startTimeOffset")
    """The time offset in seconds that defines the lookback period for the query."""

    end_time_offset: Optional[int] = Field(default=UNSET, alias="endTimeOffset")
    """The time offset in seconds that defines the end of the lookback period for the query."""

    destination_configuration: Optional[DestinationConfiguration] = Field(
        default=UNSET, alias="destinationConfiguration"
    )
    state: Optional[StateVariantCuirjmOrStr] = UNSET
    """The current state of the scheduled query."""

    schedule_type: Optional[ScheduleTypeOrStr] = Field(default=UNSET, alias="scheduleType")
    """The schedule type of the scheduled query. Valid values are CUSTOMER_MANAGED and AWS_MANAGED."""

    last_triggered_time: Optional[int] = Field(default=UNSET, alias="lastTriggeredTime")
    """The timestamp when the scheduled query was last executed."""

    last_execution_status: Optional[LastExecutionStatusOrStr] = Field(default=UNSET, alias="lastExecutionStatus")
    """The status of the most recent execution of the scheduled query."""

    schedule_start_time: Optional[int] = Field(default=UNSET, alias="scheduleStartTime")
    """The start time for the scheduled query in Unix epoch format."""

    schedule_end_time: Optional[int] = Field(default=UNSET, alias="scheduleEndTime")
    """The end time for the scheduled query in Unix epoch format."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The ARN of the IAM role used to execute the query and deliver results."""

    creation_time: Optional[int] = Field(default=UNSET, alias="creationTime")
    """The timestamp when the scheduled query was created."""

    last_updated_time: Optional[int] = Field(default=UNSET, alias="lastUpdatedTime")
    """The timestamp when the scheduled query was last updated."""


class GetScheduledQueryResponseDict(TypedDict):
    scheduled_query_arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    query_language: NotRequired[QueryLanguageGetScheduledQueryResponseOrStr]
    query_string: NotRequired[str]
    log_group_identifiers: NotRequired[list[str]]
    schedule_expression: NotRequired[str]
    timezone: NotRequired[str]
    start_time_offset: NotRequired[int]
    end_time_offset: NotRequired[int]
    destination_configuration: NotRequired[DestinationConfigurationDict]
    state: NotRequired[StateVariantCuirjmOrStr]
    schedule_type: NotRequired[ScheduleTypeOrStr]
    last_triggered_time: NotRequired[int]
    last_execution_status: NotRequired[LastExecutionStatusOrStr]
    schedule_start_time: NotRequired[int]
    schedule_end_time: NotRequired[int]
    execution_role_arn: NotRequired[str]
    creation_time: NotRequired[int]
    last_updated_time: NotRequired[int]
