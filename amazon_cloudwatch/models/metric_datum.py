from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dimension import Dimension, DimensionDict
from .enums.unit_metric_datum import UnitMetricDatumOrStr
from .statistic_set import StatisticSet, StatisticSetDict


class MetricDatum(SdkBaseModel):
    metric_name: str = Field(alias="MetricName")
    """The name of the metric."""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """The dimensions associated with the metric."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The time the metric data was received, expressed as the number of milliseconds since Jan 1, 1970 00:00:00 UTC."""

    value: Optional[float] = Field(default=UNSET, alias="Value")
    """The value for the metric. Although the parameter accepts numbers of type Double, CloudWatch rejects values that
    are either too small or too large. Values must be in the range of -2^360 to 2^360. In addition, special values (for
    example, NaN, +Infinity, -Infinity) are not supported."""

    statistic_values: Optional[StatisticSet] = Field(default=UNSET, alias="StatisticValues")
    values: Optional[list[float]] = Field(default=UNSET, alias="Values")
    """Array of numbers representing the values for the metric during the period. Each unique value is listed just once
    in this array, and the corresponding number in the Counts array specifies the number of times that value occurred
    during the period. You can include up to 150 unique values in each PutMetricData action that specifies a Values
    array. Although the Values array accepts numbers of type Double, CloudWatch rejects values that are either too small
    or too large. Values must be in the range of -2^360 to 2^360. In addition, special values (for example, NaN,
    +Infinity, -Infinity) are not suppo"""

    counts: Optional[list[float]] = Field(default=UNSET, alias="Counts")
    """Array of numbers that is used along with the Values array. Each number in the Count array is the number of times
    the corresponding value in the Values array occurred during the period. If you omit the Counts array, the default of
    1 is used as the value for each count. If you include a Counts array, it must include the same amount of values as
    the Values array."""

    unit: Optional[UnitMetricDatumOrStr] = Field(default=UNSET, alias="Unit")
    """When you are using a Put operation, this defines what unit you want to use when storing the metric. In a Get
    operation, this displays the unit that is used for the metric."""

    storage_resolution: Optional[int] = Field(default=UNSET, alias="StorageResolution")
    """Valid values are 1 and 60. Setting this to 1 specifies this metric as a high-resolution metric, so that
    CloudWatch stores the metric with sub-minute resolution down to one second. Setting this to 60 specifies this metric
    as a regular-resolution metric, which CloudWatch stores at 1-minute resolution. Currently, high resolution is
    available only for custom metrics. For more information about high-resolution metrics, see High-Resolution Metrics
    in the Amazon CloudWatch User Guide. This field is optional, if you do not specify it the default of 60 is used."""


class MetricDatumDict(TypedDict):
    metric_name: str
    dimensions: NotRequired[list[DimensionDict]]
    timestamp: NotRequired[RFC3339DateTime]
    value: NotRequired[float]
    statistic_values: NotRequired[StatisticSetDict]
    values: NotRequired[list[float]]
    counts: NotRequired[list[float]]
    unit: NotRequired[UnitMetricDatumOrStr]
    storage_resolution: NotRequired[int]
