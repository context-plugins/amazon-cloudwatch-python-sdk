from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .action_configuration import ActionConfiguration, ActionConfigurationDict
from .enums.comparison_operator_log_alarm import ComparisonOperatorLogAlarmOrStr
from .enums.evaluation_state_log_alarm import EvaluationStateLogAlarmOrStr
from .enums.state_value import StateValueOrStr
from .scheduled_query_configuration import ScheduledQueryConfiguration, ScheduledQueryConfigurationDict
from .warm_up_configuration import WarmUpConfiguration, WarmUpConfigurationDict


class LogAlarm(SdkBaseModel):
    alarm_name: Optional[str] = Field(default=UNSET, alias="AlarmName")
    """The name of the alarm."""

    alarm_arn: Optional[str] = Field(default=UNSET, alias="AlarmArn")
    """The Amazon Resource Name (ARN) of the alarm."""

    alarm_description: Optional[str] = Field(default=UNSET, alias="AlarmDescription")
    """The description of the alarm."""

    alarm_configuration_updated_timestamp: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="AlarmConfigurationUpdatedTimestamp"
    )
    """The time stamp of the last update to the alarm configuration."""

    actions_enabled: Optional[bool] = Field(default=UNSET, alias="ActionsEnabled")
    """Indicates whether actions should be executed during any changes to the alarm state."""

    ok_actions: Optional[list[str]] = Field(default=UNSET, alias="OKActions")
    """The actions to execute when this alarm transitions to the OK state from any other state. Each action is specified
    as an Amazon Resource Name (ARN)."""

    alarm_actions: Optional[list[str]] = Field(default=UNSET, alias="AlarmActions")
    """The actions to execute when this alarm transitions to the ALARM state from any other state. Each action is
    specified as an Amazon Resource Name (ARN)."""

    insufficient_data_actions: Optional[list[str]] = Field(default=UNSET, alias="InsufficientDataActions")
    """The actions to execute when this alarm transitions to the INSUFFICIENT_DATA state from any other state. Each
    action is specified as an Amazon Resource Name (ARN)."""

    state_value: Optional[StateValueOrStr] = Field(default=UNSET, alias="StateValue")
    """The state value for the alarm."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """An explanation for the alarm state, in text format."""

    state_reason_data: Optional[str] = Field(default=UNSET, alias="StateReasonData")
    """An explanation for the alarm state, in JSON format."""

    state_updated_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StateUpdatedTimestamp")
    """The time stamp of the last update to the value of either the StateValue or EvaluationState parameters."""

    scheduled_query_configuration: Optional[ScheduledQueryConfiguration] = Field(
        default=UNSET, alias="ScheduledQueryConfiguration"
    )
    query_results_to_evaluate: Optional[int] = Field(default=UNSET, alias="QueryResultsToEvaluate")
    """The number of most recent scheduled query results that the alarm evaluates against the threshold (the N in M-of-N
    evaluation)."""

    query_results_to_alarm: Optional[int] = Field(default=UNSET, alias="QueryResultsToAlarm")
    """The number of query results, out of the most recent QueryResultsToEvaluate results, that must breach the
    threshold to trigger the alarm to transition to ALARM (the M in M-of-N evaluation)."""

    threshold: Optional[float] = Field(default=UNSET, alias="Threshold")
    """The value to compare with the aggregated query result."""

    comparison_operator: Optional[ComparisonOperatorLogAlarmOrStr] = Field(default=UNSET, alias="ComparisonOperator")
    """The arithmetic operation to use when comparing the aggregated query result and the threshold. The aggregated
    query result is used as the first operand."""

    treat_missing_data: Optional[str] = Field(default=UNSET, alias="TreatMissingData")
    """How this alarm handles missing data points. Valid values are breaching, notBreaching, ignore, and missing."""

    state_transitioned_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StateTransitionedTimestamp")
    """The date and time that the alarm's StateValue most recently changed."""

    evaluation_state: Optional[EvaluationStateLogAlarmOrStr] = Field(default=UNSET, alias="EvaluationState")
    """If the value of this field is EVALUATION_ERROR, it indicates configuration errors in the alarm setup that require
    review and correction. Refer to the StateReason field of the alarm for more details. If the value of this field is
    EVALUATION_FAILURE, it indicates temporary CloudWatch issues. We recommend manual monitoring until the issue is
    resolved. If the value of this field is PARTIAL_DATA, it indicates that the query returned the maximum 500
    contributor groups but more matched. The alarm evaluates the available contributors, but results might be
    incomplete."""

    action_log_line_count: Optional[int] = Field(default=UNSET, alias="ActionLogLineCount")
    """The number of log lines from the most recent scheduled query execution that are included in alarm action
    notifications. Valid range is 0 through 50. A value of 0 means no log lines are included."""

    action_log_line_role_arn: Optional[str] = Field(default=UNSET, alias="ActionLogLineRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that CloudWatch assumes to retrieve log events for inclusion in
    alarm action notifications. Set when ActionLogLineCount is greater than 0."""

    warm_up_configuration: Optional[WarmUpConfiguration] = Field(default=UNSET, alias="WarmUpConfiguration")
    action_configuration: Optional[ActionConfiguration] = Field(default=UNSET, alias="ActionConfiguration")


class LogAlarmDict(TypedDict):
    alarm_name: NotRequired[str]
    alarm_arn: NotRequired[str]
    alarm_description: NotRequired[str]
    alarm_configuration_updated_timestamp: NotRequired[RFC3339DateTime]
    actions_enabled: NotRequired[bool]
    ok_actions: NotRequired[list[str]]
    alarm_actions: NotRequired[list[str]]
    insufficient_data_actions: NotRequired[list[str]]
    state_value: NotRequired[StateValueOrStr]
    state_reason: NotRequired[str]
    state_reason_data: NotRequired[str]
    state_updated_timestamp: NotRequired[RFC3339DateTime]
    scheduled_query_configuration: NotRequired[ScheduledQueryConfigurationDict]
    query_results_to_evaluate: NotRequired[int]
    query_results_to_alarm: NotRequired[int]
    threshold: NotRequired[float]
    comparison_operator: NotRequired[ComparisonOperatorLogAlarmOrStr]
    treat_missing_data: NotRequired[str]
    state_transitioned_timestamp: NotRequired[RFC3339DateTime]
    evaluation_state: NotRequired[EvaluationStateLogAlarmOrStr]
    action_log_line_count: NotRequired[int]
    action_log_line_role_arn: NotRequired[str]
    warm_up_configuration: NotRequired[WarmUpConfigurationDict]
    action_configuration: NotRequired[ActionConfigurationDict]
