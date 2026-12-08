from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.comparison_operator_amazon_cloud_watch_operations_api import (
    ComparisonOperatorAmazonCloudWatchOperationsApiOrStr,
)
from .service_level_indicator_metric import ServiceLevelIndicatorMetric, ServiceLevelIndicatorMetricDict


class ServiceLevelIndicator(SdkBaseModel):
    sli_metric: ServiceLevelIndicatorMetric = Field(alias="SliMetric")
    metric_threshold: float = Field(alias="MetricThreshold")
    """The value that the SLI metric is compared to."""

    comparison_operator: ComparisonOperatorAmazonCloudWatchOperationsApiOrStr = Field(alias="ComparisonOperator")
    """The arithmetic operation used when comparing the specified metric to the threshold."""


class ServiceLevelIndicatorDict(TypedDict):
    sli_metric: ServiceLevelIndicatorMetricDict
    metric_threshold: float
    comparison_operator: ComparisonOperatorAmazonCloudWatchOperationsApiOrStr
