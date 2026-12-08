from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_configuration import ActionConfiguration, ActionConfigurationDict
from .dimension import Dimension, DimensionDict
from .enums.comparison_operator_put_metric_alarm_input import ComparisonOperatorPutMetricAlarmInputOrStr
from .enums.statistic_put_metric_alarm_input import StatisticPutMetricAlarmInputOrStr
from .enums.unit_put_metric_alarm_input import UnitPutMetricAlarmInputOrStr
from .evaluation_criteria import EvaluationCriteria, EvaluationCriteriaDict
from .evaluation_window import EvaluationWindow, EvaluationWindowDict
from .metric_data_query import MetricDataQuery, MetricDataQueryDict
from .tag_model import TagModel, TagModelDict
from .warm_up_configuration import WarmUpConfiguration, WarmUpConfigurationDict


class PutMetricAlarmInput(SdkBaseModel):
    alarm_name: str = Field(alias="AlarmName")
    """The name for the alarm. This name must be unique within the Region. The name must contain only UTF-8 characters,
    and can't contain ASCII control characters"""

    alarm_description: Optional[str] = Field(default=UNSET, alias="AlarmDescription")
    """The description for the alarm."""

    actions_enabled: Optional[bool] = Field(default=UNSET, alias="ActionsEnabled")
    """Indicates whether actions should be executed during any changes to the alarm state. The default is TRUE."""

    ok_actions: Optional[list[str]] = Field(default=UNSET, alias="OKActions")
    """The actions to execute when this alarm transitions to an OK state from any other state. Each action is specified
    as an Amazon Resource Name (ARN). Valid values: EC2 actions: arn:aws:automate:region:ec2:stop
    arn:aws:automate:region:ec2:terminate arn:aws:automate:region:ec2:reboot arn:aws:automate:region:ec2:recover
    arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Stop/1.0
    arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Terminate/1.0
    arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Reboot/1.0
    arn:aws:swf:region:account-id:action/actions/AWS_EC2.Insta"""

    alarm_actions: Optional[list[str]] = Field(default=UNSET, alias="AlarmActions")
    """The actions to execute when this alarm transitions to the ALARM state from any other state. Each action is
    specified as an Amazon Resource Name (ARN). Valid values: EC2 actions: arn:aws:automate:region:ec2:stop
    arn:aws:automate:region:ec2:terminate arn:aws:automate:region:ec2:reboot arn:aws:automate:region:ec2:recover
    arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Stop/1.0
    arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Terminate/1.0
    arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Reboot/1.0
    arn:aws:swf:region:account-id:action/actions/AWS_EC2.I"""

    insufficient_data_actions: Optional[list[str]] = Field(default=UNSET, alias="InsufficientDataActions")
    """The actions to execute when this alarm transitions to the INSUFFICIENT_DATA state from any other state. Each
    action is specified as an Amazon Resource Name (ARN). Valid values: EC2 actions: arn:aws:automate:region:ec2:stop
    arn:aws:automate:region:ec2:terminate arn:aws:automate:region:ec2:reboot arn:aws:automate:region:ec2:recover
    arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Stop/1.0
    arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Terminate/1.0
    arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Reboot/1.0
    arn:aws:swf:region:account-id:action/actio"""

    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """The name for the metric associated with the alarm. For each PutMetricAlarm operation, you must specify either
    MetricName, a Metrics array, or an EvaluationCriteria. If you are creating an alarm based on a math expression, you
    cannot specify this parameter, or any of the Namespace, Dimensions, Period, Unit, Statistic, or ExtendedStatistic
    parameters. Instead, you specify all this information in the Metrics array."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The namespace for the metric associated specified in MetricName."""

    statistic: Optional[StatisticPutMetricAlarmInputOrStr] = Field(default=UNSET, alias="Statistic")
    """The statistic for the metric specified in MetricName, other than percentile. For percentile statistics, use
    ExtendedStatistic. When you call PutMetricAlarm and specify a MetricName, you must specify either Statistic or
    ExtendedStatistic, but not both."""

    extended_statistic: Optional[str] = Field(default=UNSET, alias="ExtendedStatistic")
    """The extended statistic for the metric specified in MetricName. When you call PutMetricAlarm and specify a
    MetricName, you must specify either Statistic or ExtendedStatistic but not both. If you specify ExtendedStatistic,
    the following are valid values: p90 tm90 tc90 ts90 wm90 IQM PR(n:m) where n and m are values of the metric TC(X%:X%)
    where X is between 10 and 90 inclusive. TM(X%:X%) where X is between 10 and 90 inclusive. TS(X%:X%) where X is
    between 10 and 90 inclusive. WM(X%:X%) where X is between 10 and 90 inclusive. For more information about these
    extended statistics, see CloudWatch sta"""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """The dimensions for the metric specified in MetricName."""

    period: Optional[int] = Field(default=UNSET, alias="Period")
    """The length, in seconds, used each time the metric specified in MetricName is evaluated. Valid values are 10, 20,
    30, and any multiple of 60. Period is required for alarms based on static thresholds. If you are creating an alarm
    based on a metric math expression, you specify the period for each metric within the objects in the Metrics array.
    Be sure to specify 10, 20, or 30 only for metrics that are stored by a PutMetricData call with a StorageResolution
    of 1. If you specify a period of 10, 20, or 30 for a metric that does not have sub-minute resolution, the alarm
    still attempts to gather data"""

    unit: Optional[UnitPutMetricAlarmInputOrStr] = Field(default=UNSET, alias="Unit")
    """The unit of measure for the statistic. For example, the units for the Amazon EC2 NetworkIn metric are Bytes
    because NetworkIn tracks the number of bytes that an instance receives on all network interfaces. You can also
    specify a unit when you create a custom metric. Units help provide conceptual meaning to your data. Metric data
    points that specify a unit of measure, such as Percent, are aggregated separately. If you are creating an alarm
    based on a metric math expression, you can specify the unit for each metric (if needed) within the objects in the
    Metrics array. If you don't specify Unit, C"""

    evaluation_periods: Optional[int] = Field(default=UNSET, alias="EvaluationPeriods")
    """The number of periods over which data is compared to the specified threshold. If you are setting an alarm that
    requires that a number of consecutive data points be breaching to trigger the alarm, this value specifies that
    number. If you are setting an "M out of N" alarm, this value is the N."""

    datapoints_to_alarm: Optional[int] = Field(default=UNSET, alias="DatapointsToAlarm")
    """The number of data points that must be breaching to trigger the alarm. This is used only if you are setting an "M
    out of N" alarm. In that case, this value is the M. For more information, see Evaluating an Alarm in the Amazon
    CloudWatch User Guide."""

    threshold: Optional[float] = Field(default=UNSET, alias="Threshold")
    """The value against which the specified statistic is compared. This parameter is required for alarms based on
    static thresholds, but should not be used for alarms based on anomaly detection models."""

    comparison_operator: Optional[ComparisonOperatorPutMetricAlarmInputOrStr] = Field(
        default=UNSET, alias="ComparisonOperator"
    )
    """The arithmetic operation to use when comparing the specified statistic and threshold. The specified statistic
    value is used as the first operand. The values LessThanLowerOrGreaterThanUpperThreshold, LessThanLowerThreshold, and
    GreaterThanUpperThreshold are used only for alarms based on anomaly detection models."""

    treat_missing_data: Optional[str] = Field(default=UNSET, alias="TreatMissingData")
    """Sets how this alarm is to handle missing data points. If TreatMissingData is omitted, the default behavior of
    missing is used. For more information, see Configuring How CloudWatch Alarms Treats Missing Data. Valid Values:
    breaching | notBreaching | ignore | missing Alarms that evaluate metrics in the AWS/DynamoDB namespace always ignore
    missing data even if you choose a different option for TreatMissingData. When an AWS/DynamoDB metric has missing
    data, alarms that evaluate that metric remain in their current state. This parameter is not applicable to PromQL
    alarms."""

    evaluate_low_sample_count_percentile: Optional[str] = Field(default=UNSET, alias="EvaluateLowSampleCountPercentile")
    """Used only for alarms based on percentiles. If you specify ignore, the alarm state does not change during periods
    with too few data points to be statistically significant. If you specify evaluate or omit this parameter, the alarm
    is always evaluated and possibly changes state no matter how many data points are available. For more information,
    see Percentile-Based CloudWatch Alarms and Low Data Samples. Valid Values: evaluate | ignore"""

    metrics: Optional[list[MetricDataQuery]] = Field(default=UNSET, alias="Metrics")
    """An array of MetricDataQuery structures that enable you to create an alarm based on the result of a metric math
    expression. For each PutMetricAlarm operation, you must specify either MetricName, a Metrics array, or an
    EvaluationCriteria. Each item in the Metrics array either retrieves a metric or performs a math expression. One item
    in the Metrics array is the expression that the alarm watches. You designate this expression by setting ReturnData
    to true for this object in the array. For more information, see MetricDataQuery. If you use the Metrics parameter,
    you cannot include the Namespace, Me"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs to associate with the alarm. You can associate as many as 50 tags with an alarm. To be
    able to associate tags with the alarm when you create the alarm, you must have the cloudwatch:TagResource
    permission. Tags can help you organize and categorize your resources. You can also use them to scope user
    permissions by granting a user permission to access or change only resources with certain tag values. If you are
    using this operation to update an existing alarm, any tags you specify in this parameter are ignored. To change the
    tags of an existing alarm, use TagResource or"""

    threshold_metric_id: Optional[str] = Field(default=UNSET, alias="ThresholdMetricId")
    """If this is an alarm based on an anomaly detection model, make this value match the ID of the
    ANOMALY_DETECTION_BAND function. For an example of how to use this parameter, see the Anomaly Detection Model Alarm
    example on this page. If your alarm uses this parameter, it cannot have Auto Scaling actions."""

    evaluation_window: Optional[EvaluationWindow] = Field(default=UNSET, alias="EvaluationWindow")
    """Exactly one member is set."""

    warm_up_configuration: Optional[WarmUpConfiguration] = Field(default=UNSET, alias="WarmUpConfiguration")
    evaluation_criteria: Optional[EvaluationCriteria] = Field(default=UNSET, alias="EvaluationCriteria")
    """Exactly one member is set."""

    evaluation_interval: Optional[int] = Field(default=UNSET, alias="EvaluationInterval")
    """The frequency, in seconds, at which the alarm is evaluated. Valid values are 10, 20, 30, and any multiple of 60.
    This parameter is required for alarms that use EvaluationCriteria, and cannot be specified for alarms configured
    with MetricName or Metrics."""

    action_configuration: Optional[ActionConfiguration] = Field(default=UNSET, alias="ActionConfiguration")


class PutMetricAlarmInputDict(TypedDict):
    alarm_name: str
    alarm_description: NotRequired[str]
    actions_enabled: NotRequired[bool]
    ok_actions: NotRequired[list[str]]
    alarm_actions: NotRequired[list[str]]
    insufficient_data_actions: NotRequired[list[str]]
    metric_name: NotRequired[str]
    namespace: NotRequired[str]
    statistic: NotRequired[StatisticPutMetricAlarmInputOrStr]
    extended_statistic: NotRequired[str]
    dimensions: NotRequired[list[DimensionDict]]
    period: NotRequired[int]
    unit: NotRequired[UnitPutMetricAlarmInputOrStr]
    evaluation_periods: NotRequired[int]
    datapoints_to_alarm: NotRequired[int]
    threshold: NotRequired[float]
    comparison_operator: NotRequired[ComparisonOperatorPutMetricAlarmInputOrStr]
    treat_missing_data: NotRequired[str]
    evaluate_low_sample_count_percentile: NotRequired[str]
    metrics: NotRequired[list[MetricDataQueryDict]]
    tags: NotRequired[list[TagModelDict]]
    threshold_metric_id: NotRequired[str]
    evaluation_window: NotRequired[EvaluationWindowDict]
    warm_up_configuration: NotRequired[WarmUpConfigurationDict]
    evaluation_criteria: NotRequired[EvaluationCriteriaDict]
    evaluation_interval: NotRequired[int]
    action_configuration: NotRequired[ActionConfigurationDict]
