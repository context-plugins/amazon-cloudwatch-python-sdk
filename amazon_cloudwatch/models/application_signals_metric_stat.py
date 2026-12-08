from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_signals_metric import ApplicationSignalsMetric, ApplicationSignalsMetricDict
from .enums.unit_amazon_cloud_watch_operations_api import UnitAmazonCloudWatchOperationsApiOrStr


class ApplicationSignalsMetricStat(SdkBaseModel):
    metric: ApplicationSignalsMetric = Field(alias="Metric")
    period: int = Field(alias="Period")
    """The granularity, in seconds, to be used for the metric. For metrics with regular resolution, a period can be as
    short as one minute (60 seconds) and must be a multiple of 60. For high-resolution metrics that are collected at
    intervals of less than one minute, the period can be 1, 5, 10, 30, 60, or any multiple of 60. High-resolution
    metrics are those metrics stored by a PutMetricData call that includes a StorageResolution of 1 second."""

    stat: str = Field(alias="Stat")
    """The statistic to use for comparison to the threshold. It can be any CloudWatch statistic or extended statistic.
    For more information about statistics, see CloudWatch statistics definitions."""

    unit: Optional[UnitAmazonCloudWatchOperationsApiOrStr] = Field(default=UNSET, alias="Unit")
    """If you omit Unit then all data that was collected with any unit is returned, along with the corresponding units
    that were specified when the data was reported to CloudWatch. If you specify a unit, the operation returns only data
    that was collected with that unit specified. If you specify a unit that does not match the data collected, the
    results of the operation are null. CloudWatch does not perform unit conversions."""


class ApplicationSignalsMetricStatDict(TypedDict):
    metric: ApplicationSignalsMetricDict
    period: int
    stat: str
    unit: NotRequired[UnitAmazonCloudWatchOperationsApiOrStr]
