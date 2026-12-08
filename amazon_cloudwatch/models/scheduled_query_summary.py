from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_configuration import DestinationConfiguration, DestinationConfigurationDict
from .enums.last_execution_status_scheduled_query_summary import LastExecutionStatusScheduledQuerySummaryOrStr
from .enums.schedule_type import ScheduleTypeOrStr
from .enums.state_variant_cuirjm import StateVariantCuirjmOrStr


class ScheduledQuerySummary(SdkBaseModel):
    scheduled_query_arn: Optional[str] = Field(default=UNSET, alias="scheduledQueryArn")
    """The ARN of the scheduled query."""

    name: Optional[str] = UNSET
    """The name of the scheduled query."""

    state: Optional[StateVariantCuirjmOrStr] = UNSET
    """The current state of the scheduled query."""

    schedule_type: Optional[ScheduleTypeOrStr] = Field(default=UNSET, alias="scheduleType")
    """The schedule type of the scheduled query. Valid values are CUSTOMER_MANAGED and AWS_MANAGED."""

    last_triggered_time: Optional[int] = Field(default=UNSET, alias="lastTriggeredTime")
    """The timestamp when the scheduled query was last executed."""

    last_execution_status: Optional[LastExecutionStatusScheduledQuerySummaryOrStr] = Field(
        default=UNSET, alias="lastExecutionStatus"
    )
    """The status of the most recent execution."""

    schedule_expression: Optional[str] = Field(default=UNSET, alias="scheduleExpression")
    """The cron expression that defines when the scheduled query runs."""

    timezone: Optional[str] = UNSET
    """The timezone used for evaluating the schedule expression."""

    destination_configuration: Optional[DestinationConfiguration] = Field(
        default=UNSET, alias="destinationConfiguration"
    )
    creation_time: Optional[int] = Field(default=UNSET, alias="creationTime")
    """The timestamp when the scheduled query was created."""

    last_updated_time: Optional[int] = Field(default=UNSET, alias="lastUpdatedTime")
    """The timestamp when the scheduled query was last updated."""


class ScheduledQuerySummaryDict(TypedDict):
    scheduled_query_arn: NotRequired[str]
    name: NotRequired[str]
    state: NotRequired[StateVariantCuirjmOrStr]
    schedule_type: NotRequired[ScheduleTypeOrStr]
    last_triggered_time: NotRequired[int]
    last_execution_status: NotRequired[LastExecutionStatusScheduledQuerySummaryOrStr]
    schedule_expression: NotRequired[str]
    timezone: NotRequired[str]
    destination_configuration: NotRequired[DestinationConfigurationDict]
    creation_time: NotRequired[int]
    last_updated_time: NotRequired[int]
