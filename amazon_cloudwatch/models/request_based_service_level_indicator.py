from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_operator_amazon_cloud_watch_operations_api import (
    ComparisonOperatorAmazonCloudWatchOperationsApiOrStr,
)
from .request_based_service_level_indicator_metric import (
    RequestBasedServiceLevelIndicatorMetric,
    RequestBasedServiceLevelIndicatorMetricDict,
)


class RequestBasedServiceLevelIndicator(SdkBaseModel):
    request_based_sli_metric: RequestBasedServiceLevelIndicatorMetric = Field(alias="RequestBasedSliMetric")
    metric_threshold: Optional[float] = Field(default=UNSET, alias="MetricThreshold")
    """This value is the threshold that the observed metric values of the SLI metric are compared to."""

    comparison_operator: Optional[ComparisonOperatorAmazonCloudWatchOperationsApiOrStr] = Field(
        default=UNSET, alias="ComparisonOperator"
    )
    """The arithmetic operation used when comparing the specified metric to the threshold."""


class RequestBasedServiceLevelIndicatorDict(TypedDict):
    request_based_sli_metric: RequestBasedServiceLevelIndicatorMetricDict
    metric_threshold: NotRequired[float]
    comparison_operator: NotRequired[ComparisonOperatorAmazonCloudWatchOperationsApiOrStr]
