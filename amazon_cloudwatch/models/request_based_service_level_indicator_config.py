from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_operator_request_based_service_level_indicator_config import (
    ComparisonOperatorRequestBasedServiceLevelIndicatorConfigOrStr,
)
from .request_based_service_level_indicator_metric_config import (
    RequestBasedServiceLevelIndicatorMetricConfig,
    RequestBasedServiceLevelIndicatorMetricConfigDict,
)


class RequestBasedServiceLevelIndicatorConfig(SdkBaseModel):
    request_based_sli_metric_config: RequestBasedServiceLevelIndicatorMetricConfig = Field(
        alias="RequestBasedSliMetricConfig"
    )
    metric_threshold: Optional[float] = Field(default=UNSET, alias="MetricThreshold")
    """The value that the SLI metric is compared to. This parameter is required if this SLO is tracking the Latency
    metric."""

    comparison_operator: Optional[ComparisonOperatorRequestBasedServiceLevelIndicatorConfigOrStr] = Field(
        default=UNSET, alias="ComparisonOperator"
    )
    """The arithmetic operation to use when comparing the specified metric to the threshold. This parameter is required
    if this SLO is tracking the Latency metric."""


class RequestBasedServiceLevelIndicatorConfigDict(TypedDict):
    request_based_sli_metric_config: RequestBasedServiceLevelIndicatorMetricConfigDict
    metric_threshold: NotRequired[float]
    comparison_operator: NotRequired[ComparisonOperatorRequestBasedServiceLevelIndicatorConfigOrStr]
