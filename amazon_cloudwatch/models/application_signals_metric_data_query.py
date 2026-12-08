from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_signals_metric_stat import ApplicationSignalsMetricStat, ApplicationSignalsMetricStatDict


class ApplicationSignalsMetricDataQuery(SdkBaseModel):
    id: str = Field(alias="Id")
    """A short name used to tie this object to the results in the response. This Id must be unique within a
    MetricDataQueries array. If you are performing math expressions on this set of data, this name represents that data
    and can serve as a variable in the metric math expression. The valid characters are letters, numbers, and
    underscore. The first character must be a lowercase letter."""

    metric_stat: Optional[ApplicationSignalsMetricStat] = Field(default=UNSET, alias="MetricStat")
    expression: Optional[str] = Field(default=UNSET, alias="Expression")
    """This field can contain a metric math expression to be performed on the other metrics that you are retrieving
    within this MetricDataQueries structure. A math expression can use the Id of the other metrics or queries to refer
    to those metrics, and can also use the Id of other expressions to use the result of those expressions. For more
    information about metric math expressions, see Metric Math Syntax and Functions in the Amazon CloudWatch User Guide.
    Within each MetricDataQuery object, you must specify either Expression or MetricStat but not both."""

    label: Optional[str] = Field(default=UNSET, alias="Label")
    """A human-readable label for this metric or expression. This is especially useful if this is an expression, so that
    you know what the value represents. If the metric or expression is shown in a CloudWatch dashboard widget, the label
    is shown. If Label is omitted, CloudWatch generates a default. You can put dynamic expressions into a label, so that
    it is more descriptive. For more information, see Using Dynamic Labels."""

    return_data: Optional[bool] = Field(default=UNSET, alias="ReturnData")
    """Use this only if you are using a metric math expression for the SLO. Specify true for ReturnData for only the one
    expression result to use as the alarm. For all other metrics and expressions in the same CreateServiceLevelObjective
    operation, specify ReturnData as false."""

    period: Optional[int] = Field(default=UNSET, alias="Period")
    """The granularity, in seconds, of the returned data points for this metric. For metrics with regular resolution, a
    period can be as short as one minute (60 seconds) and must be a multiple of 60. For high-resolution metrics that are
    collected at intervals of less than one minute, the period can be 1, 5, 10, 30, 60, or any multiple of 60.
    High-resolution metrics are those metrics stored by a PutMetricData call that includes a StorageResolution of 1
    second. If the StartTime parameter specifies a time stamp that is greater than 3 hours ago, you must specify the
    period as follows or no data points in"""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID of the account where this metric is located. If you are performing this operation in a monitoring account,
    use this to specify which source account to retrieve this metric from."""


class ApplicationSignalsMetricDataQueryDict(TypedDict):
    id: str
    metric_stat: NotRequired[ApplicationSignalsMetricStatDict]
    expression: NotRequired[str]
    label: NotRequired[str]
    return_data: NotRequired[bool]
    period: NotRequired[int]
    account_id: NotRequired[str]
