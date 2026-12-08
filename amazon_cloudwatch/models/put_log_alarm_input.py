from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_configuration import ActionConfiguration, ActionConfigurationDict
from .enums.comparison_operator_amazon_cloud_watch_amazon_cloudwatch_api_api import (
    ComparisonOperatorAmazonCloudWatchAmazonCloudwatchApiApiOrStr,
)
from .scheduled_query_configuration import ScheduledQueryConfiguration, ScheduledQueryConfigurationDict
from .tag_model import TagModel, TagModelDict
from .warm_up_configuration import WarmUpConfiguration, WarmUpConfigurationDict


class PutLogAlarmInput(SdkBaseModel):
    alarm_name: str = Field(alias="AlarmName")
    """The name for the alarm. This name must be unique within the Amazon Web Services account and Region."""

    alarm_description: Optional[str] = Field(default=UNSET, alias="AlarmDescription")
    """The description for the alarm."""

    scheduled_query_configuration: ScheduledQueryConfiguration = Field(alias="ScheduledQueryConfiguration")
    action_log_line_count: Optional[int] = Field(default=UNSET, alias="ActionLogLineCount")
    """The number of log lines from the most recent scheduled query execution to include in alarm action notifications.
    Valid range is 0 through 50. The default is 0, which means no log lines are included."""

    action_log_line_role_arn: Optional[str] = Field(default=UNSET, alias="ActionLogLineRoleArn")
    """The Amazon Resource Name (ARN) of an IAM role that CloudWatch assumes to retrieve log events for inclusion in
    alarm action notifications. Required when ActionLogLineCount is greater than 0."""

    actions_enabled: Optional[bool] = Field(default=UNSET, alias="ActionsEnabled")
    """Indicates whether actions should be executed during any changes to the alarm state. The default is true."""

    ok_actions: Optional[list[str]] = Field(default=UNSET, alias="OKActions")
    """The actions to execute when this alarm transitions to the OK state from any other state. Each action is specified
    as an Amazon Resource Name (ARN). Valid Values: Amazon SNS actions: arn:aws:sns:region:account-id:sns-topic-name
    Lambda actions: Invoke the latest version of a Lambda function:
    arn:aws:lambda:region:account-id:function:function-name Invoke a specific version of a Lambda function:
    arn:aws:lambda:region:account-id:function:function-name:version-number Invoke a function by using an alias Lambda
    function: arn:aws:lambda:region:account-id:function:function-name:alias-name"""

    alarm_actions: Optional[list[str]] = Field(default=UNSET, alias="AlarmActions")
    """The actions to execute when this alarm transitions to the ALARM state from any other state. Each action is
    specified as an Amazon Resource Name (ARN). Valid Values: Amazon SNS actions:
    arn:aws:sns:region:account-id:sns-topic-name Lambda actions: Invoke the latest version of a Lambda function:
    arn:aws:lambda:region:account-id:function:function-name Invoke a specific version of a Lambda function:
    arn:aws:lambda:region:account-id:function:function-name:version-number Invoke a function by using an alias Lambda
    function: arn:aws:lambda:region:account-id:function:function-name:alias-name Systems Man"""

    insufficient_data_actions: Optional[list[str]] = Field(default=UNSET, alias="InsufficientDataActions")
    """The actions to execute when this alarm transitions to the INSUFFICIENT_DATA state from any other state. Each
    action is specified as an Amazon Resource Name (ARN). Valid Values: Amazon SNS actions:
    arn:aws:sns:region:account-id:sns-topic-name Lambda actions: Invoke the latest version of a Lambda function:
    arn:aws:lambda:region:account-id:function:function-name Invoke a specific version of a Lambda function:
    arn:aws:lambda:region:account-id:function:function-name:version-number Invoke a function by using an alias Lambda
    function: arn:aws:lambda:region:account-id:function:function-name:alias-name"""

    query_results_to_evaluate: int = Field(alias="QueryResultsToEvaluate")
    """The number of most recent scheduled query results to evaluate against the threshold (the N in M-of-N evaluation).
    Valid range is 1 through 100."""

    query_results_to_alarm: int = Field(alias="QueryResultsToAlarm")
    """The number of query results, out of the most recent QueryResultsToEvaluate results, that must breach the
    threshold to trigger the alarm to transition to ALARM (the M in M-of-N evaluation). Must be less than or equal to
    QueryResultsToEvaluate."""

    threshold: float = Field(alias="Threshold")
    """The value to compare with the aggregated query result."""

    comparison_operator: ComparisonOperatorAmazonCloudWatchAmazonCloudwatchApiApiOrStr = Field(
        alias="ComparisonOperator"
    )
    """The arithmetic operation to use when comparing the aggregated query result and the threshold. The aggregated
    query result is used as the first operand. Valid values are GreaterThanThreshold, GreaterThanOrEqualToThreshold,
    LessThanThreshold, and LessThanOrEqualToThreshold."""

    treat_missing_data: Optional[str] = Field(default=UNSET, alias="TreatMissingData")
    """Sets how this alarm is to handle missing data points. Valid values are breaching, notBreaching, ignore, and
    missing. If this parameter is omitted, the default behavior of missing is used."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs to associate with the alarm. You can use tags to categorize and manage your alarms."""

    warm_up_configuration: Optional[WarmUpConfiguration] = Field(default=UNSET, alias="WarmUpConfiguration")
    action_configuration: Optional[ActionConfiguration] = Field(default=UNSET, alias="ActionConfiguration")


class PutLogAlarmInputDict(TypedDict):
    alarm_name: str
    alarm_description: NotRequired[str]
    scheduled_query_configuration: ScheduledQueryConfigurationDict
    action_log_line_count: NotRequired[int]
    action_log_line_role_arn: NotRequired[str]
    actions_enabled: NotRequired[bool]
    ok_actions: NotRequired[list[str]]
    alarm_actions: NotRequired[list[str]]
    insufficient_data_actions: NotRequired[list[str]]
    query_results_to_evaluate: int
    query_results_to_alarm: int
    threshold: float
    comparison_operator: ComparisonOperatorAmazonCloudWatchAmazonCloudwatchApiApiOrStr
    treat_missing_data: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    warm_up_configuration: NotRequired[WarmUpConfigurationDict]
    action_configuration: NotRequired[ActionConfigurationDict]
