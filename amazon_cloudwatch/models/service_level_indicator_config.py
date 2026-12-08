from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_operator_service_level_indicator_config import ComparisonOperatorServiceLevelIndicatorConfigOrStr
from .service_level_indicator_metric_config import (
    ServiceLevelIndicatorMetricConfig,
    ServiceLevelIndicatorMetricConfigDict,
)


class ServiceLevelIndicatorConfig(SdkBaseModel):
    sli_metric_config: ServiceLevelIndicatorMetricConfig = Field(alias="SliMetricConfig")
    metric_threshold: Optional[float] = Field(default=UNSET, alias="MetricThreshold")
    """This parameter is used only when a request-based SLO tracks the Latency metric. Specify the threshold value that
    the observed Latency metric values are to be compared to. This is not required if CreateRecommendedSlo is set to
    true."""

    comparison_operator: Optional[ComparisonOperatorServiceLevelIndicatorConfigOrStr] = Field(
        default=UNSET, alias="ComparisonOperator"
    )
    """The arithmetic operation to use when comparing the specified metric to the threshold. This is not required if
    CreateRecommendedSlo is set to true."""


class ServiceLevelIndicatorConfigDict(TypedDict):
    sli_metric_config: ServiceLevelIndicatorMetricConfigDict
    metric_threshold: NotRequired[float]
    comparison_operator: NotRequired[ComparisonOperatorServiceLevelIndicatorConfigOrStr]
