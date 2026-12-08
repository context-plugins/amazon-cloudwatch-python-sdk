from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_stat import MetricStat, MetricStatDict


class MetricDataQuery(SdkBaseModel):
    id: str = Field(alias="Id")
    """A short name used to tie this object to the results in the response. This name must be unique within a single
    call to GetMetricData. If you are performing math expressions on this set of data, this name represents that data
    and can serve as a variable in the mathematical expression. The valid characters are letters, numbers, and
    underscore. The first character must be a lowercase letter."""

    metric_stat: Optional[MetricStat] = Field(default=UNSET, alias="MetricStat")
    expression: Optional[str] = Field(default=UNSET, alias="Expression")
    """This field can contain either a Metrics Insights query, or a metric math expression to be performed on the
    returned data. For more information about Metrics Insights queries, see Metrics Insights query components and syntax
    in the Amazon CloudWatch User Guide. A math expression can use the Id of the other metrics or queries to refer to
    those metrics, and can also use the Id of other expressions to use the result of those expressions. For more
    information about metric math expressions, see Metric Math Syntax and Functions in the Amazon CloudWatch User Guide.
    Within each MetricDataQuery object,"""

    label: Optional[str] = Field(default=UNSET, alias="Label")
    """A human-readable label for this metric or expression. This is especially useful if this is an expression, so that
    you know what the value represents. If the metric or expression is shown in a CloudWatch dashboard widget, the label
    is shown. If Label is omitted, CloudWatch generates a default. You can put dynamic expressions into a label, so that
    it is more descriptive. For more information, see Using Dynamic Labels."""

    return_data: Optional[bool] = Field(default=UNSET, alias="ReturnData")
    """When used in GetMetricData, this option indicates whether to return the timestamps and raw data values of this
    metric. If you are performing this call just to do math expressions and do not also need the raw data returned, you
    can specify false. If you omit this, the default of true is used. When used in PutMetricAlarm, specify true for the
    one expression result to use as the alarm. For all other metrics and expressions in the same PutMetricAlarm
    operation, specify ReturnData as False."""

    period: Optional[int] = Field(default=UNSET, alias="Period")
    """The granularity, in seconds, of the returned data points. For metrics with regular resolution, a period can be as
    short as one minute (60 seconds) and must be a multiple of 60. For high-resolution metrics that are collected at
    intervals of less than one minute, the period can be 1, 5, 10, 20, 30, 60, or any multiple of 60. High-resolution
    metrics are those metrics stored by a PutMetricData operation that includes a StorageResolution of 1 second."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID of the account where the metrics are located. If you are performing a GetMetricData operation in a
    monitoring account, use this to specify which account to retrieve this metric from. If you are performing a
    PutMetricAlarm operation, use this to specify which account contains the metric that the alarm is watching."""


class MetricDataQueryDict(TypedDict):
    id: str
    metric_stat: NotRequired[MetricStatDict]
    expression: NotRequired[str]
    label: NotRequired[str]
    return_data: NotRequired[bool]
    period: NotRequired[int]
    account_id: NotRequired[str]
