from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dimension import Dimension, DimensionDict
from .enums.statistic import StatisticOrStr
from .enums.unit import UnitOrStr


class DescribeAlarmsForMetricInput(SdkBaseModel):
    metric_name: str = Field(alias="MetricName")
    """The name of the metric."""

    namespace: str = Field(alias="Namespace")
    """The namespace of the metric."""

    statistic: Optional[StatisticOrStr] = Field(default=UNSET, alias="Statistic")
    """The statistic for the metric, other than percentiles. For percentile statistics, use ExtendedStatistics."""

    extended_statistic: Optional[str] = Field(default=UNSET, alias="ExtendedStatistic")
    """The percentile statistic for the metric. Specify a value between p0.0 and p100."""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """The dimensions associated with the metric. If the metric has any associated dimensions, you must specify them in
    order for the call to succeed."""

    period: Optional[int] = Field(default=UNSET, alias="Period")
    """The period, in seconds, over which the statistic is applied."""

    unit: Optional[UnitOrStr] = Field(default=UNSET, alias="Unit")
    """The unit for the metric."""


class DescribeAlarmsForMetricInputDict(TypedDict):
    metric_name: str
    namespace: str
    statistic: NotRequired[StatisticOrStr]
    extended_statistic: NotRequired[str]
    dimensions: NotRequired[list[DimensionDict]]
    period: NotRequired[int]
    unit: NotRequired[UnitOrStr]
