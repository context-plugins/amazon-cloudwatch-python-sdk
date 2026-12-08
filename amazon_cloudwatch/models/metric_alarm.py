from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .action_configuration import ActionConfiguration, ActionConfigurationDict
from .dimension import Dimension, DimensionDict
from .enums.comparison_operator import ComparisonOperatorOrStr
from .enums.evaluation_state import EvaluationStateOrStr
from .enums.state_value import StateValueOrStr
from .enums.statistic_metric_alarm import StatisticMetricAlarmOrStr
from .enums.unit_metric_alarm import UnitMetricAlarmOrStr
from .evaluation_criteria import EvaluationCriteria, EvaluationCriteriaDict
from .evaluation_window import EvaluationWindow, EvaluationWindowDict
from .metric_data_query import MetricDataQuery, MetricDataQueryDict
from .warm_up_configuration import WarmUpConfiguration, WarmUpConfigurationDict


class MetricAlarm(SdkBaseModel):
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

    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """The name of the metric associated with the alarm, if this is an alarm based on a single metric."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The namespace of the metric associated with the alarm."""

    statistic: Optional[StatisticMetricAlarmOrStr] = Field(default=UNSET, alias="Statistic")
    """The statistic for the metric associated with the alarm, other than percentile. For percentile statistics, use
    ExtendedStatistic."""

    extended_statistic: Optional[str] = Field(default=UNSET, alias="ExtendedStatistic")
    """The percentile statistic for the metric associated with the alarm. Specify a value between p0.0 and p100."""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """The dimensions for the metric associated with the alarm."""

    period: Optional[int] = Field(default=UNSET, alias="Period")
    """The period, in seconds, over which the statistic is applied."""

    unit: Optional[UnitMetricAlarmOrStr] = Field(default=UNSET, alias="Unit")
    """The unit of the metric associated with the alarm."""

    evaluation_periods: Optional[int] = Field(default=UNSET, alias="EvaluationPeriods")
    """The number of periods over which data is compared to the specified threshold."""

    datapoints_to_alarm: Optional[int] = Field(default=UNSET, alias="DatapointsToAlarm")
    """The number of data points that must be breaching to trigger the alarm."""

    threshold: Optional[float] = Field(default=UNSET, alias="Threshold")
    """The value to compare with the specified statistic."""

    comparison_operator: Optional[ComparisonOperatorOrStr] = Field(default=UNSET, alias="ComparisonOperator")
    """The arithmetic operation to use when comparing the specified statistic and threshold. The specified statistic
    value is used as the first operand."""

    treat_missing_data: Optional[str] = Field(default=UNSET, alias="TreatMissingData")
    """Sets how this alarm is to handle missing data points. The valid values are breaching, notBreaching, ignore, and
    missing. For more information, see Configuring how CloudWatch alarms treat missing data. If this parameter is
    omitted, the default behavior of missing is used. This parameter is not applicable to PromQL alarms."""

    evaluate_low_sample_count_percentile: Optional[str] = Field(default=UNSET, alias="EvaluateLowSampleCountPercentile")
    """Used only for alarms based on percentiles. If ignore, the alarm state does not change during periods with too few
    data points to be statistically significant. If evaluate or this parameter is not used, the alarm is always
    evaluated and possibly changes state no matter how many data points are available."""

    metrics: Optional[list[MetricDataQuery]] = Field(default=UNSET, alias="Metrics")
    """An array of MetricDataQuery structures, used in an alarm based on a metric math expression. Each structure either
    retrieves a metric or performs a math expression. One item in the Metrics array is the math expression that the
    alarm watches. This expression by designated by having ReturnData set to true."""

    threshold_metric_id: Optional[str] = Field(default=UNSET, alias="ThresholdMetricId")
    """In an alarm based on an anomaly detection model, this is the ID of the ANOMALY_DETECTION_BAND function used as
    the threshold for the alarm."""

    evaluation_state: Optional[EvaluationStateOrStr] = Field(default=UNSET, alias="EvaluationState")
    """If the value of this field is PARTIAL_DATA, it indicates that not all the available data was able to be retrieved
    due to quota limitations. For more information, see Create alarms on Metrics Insights queries. If the value of this
    field is EVALUATION_ERROR, it indicates configuration errors in alarm setup that require review and correction.
    Refer to StateReason field of the alarm for more details. If the value of this field is EVALUATION_FAILURE, it
    indicates temporary CloudWatch issues. We recommend manual monitoring until the issue is resolved"""

    state_transitioned_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StateTransitionedTimestamp")
    """The date and time that the alarm's StateValue most recently changed."""

    evaluation_window: Optional[EvaluationWindow] = Field(default=UNSET, alias="EvaluationWindow")
    """Exactly one member is set."""

    warm_up_configuration: Optional[WarmUpConfiguration] = Field(default=UNSET, alias="WarmUpConfiguration")
    evaluation_criteria: Optional[EvaluationCriteria] = Field(default=UNSET, alias="EvaluationCriteria")
    """Exactly one member is set."""

    evaluation_interval: Optional[int] = Field(default=UNSET, alias="EvaluationInterval")
    """The frequency, in seconds, at which the alarm is evaluated."""

    action_configuration: Optional[ActionConfiguration] = Field(default=UNSET, alias="ActionConfiguration")


class MetricAlarmDict(TypedDict):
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
    metric_name: NotRequired[str]
    namespace: NotRequired[str]
    statistic: NotRequired[StatisticMetricAlarmOrStr]
    extended_statistic: NotRequired[str]
    dimensions: NotRequired[list[DimensionDict]]
    period: NotRequired[int]
    unit: NotRequired[UnitMetricAlarmOrStr]
    evaluation_periods: NotRequired[int]
    datapoints_to_alarm: NotRequired[int]
    threshold: NotRequired[float]
    comparison_operator: NotRequired[ComparisonOperatorOrStr]
    treat_missing_data: NotRequired[str]
    evaluate_low_sample_count_percentile: NotRequired[str]
    metrics: NotRequired[list[MetricDataQueryDict]]
    threshold_metric_id: NotRequired[str]
    evaluation_state: NotRequired[EvaluationStateOrStr]
    state_transitioned_timestamp: NotRequired[RFC3339DateTime]
    evaluation_window: NotRequired[EvaluationWindowDict]
    warm_up_configuration: NotRequired[WarmUpConfigurationDict]
    evaluation_criteria: NotRequired[EvaluationCriteriaDict]
    evaluation_interval: NotRequired[int]
    action_configuration: NotRequired[ActionConfigurationDict]
