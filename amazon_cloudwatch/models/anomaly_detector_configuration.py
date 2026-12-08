from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.adaptation_speed import AdaptationSpeedOrStr
from .enums.outlier_filtering_strength import OutlierFilteringStrengthOrStr
from .range import Range, RangeDict


class AnomalyDetectorConfiguration(SdkBaseModel):
    excluded_time_ranges: Optional[list[Range]] = Field(default=UNSET, alias="ExcludedTimeRanges")
    """An array of time ranges to exclude from use when the anomaly detection model is trained. Use this to make sure
    that events that could cause unusual values for the metric, such as deployments, aren't used when CloudWatch creates
    the model."""

    metric_timezone: Optional[str] = Field(default=UNSET, alias="MetricTimezone")
    """The time zone to use for the metric. This is useful to enable the model to automatically account for daylight
    savings time changes if the metric is sensitive to such time changes. To specify a time zone, use the name of the
    time zone as specified in the standard tz database. For more information, see tz database."""

    adaptation_speed: Optional[AdaptationSpeedOrStr] = Field(default=UNSET, alias="AdaptationSpeed")
    """The speed at which the anomaly detection model adapts to sustained changes in the metric's baseline. Faster
    adaptation lets the model track shifting workloads sooner, but increases the chance that the model treats a real,
    lasting change as normal. Valid values: FAST - The model adapts quickly to sustained changes in the baseline. NORMAL
    - The model adapts at a moderate pace. This is the default value. SLOW - The model adapts slowly, reducing the risk
    of treating a real change as normal."""

    outlier_filtering_strength: Optional[OutlierFilteringStrengthOrStr] = Field(
        default=UNSET, alias="OutlierFilteringStrength"
    )
    """The aggressiveness with which CloudWatch filters outliers from the metric data that the anomaly detection model
    uses. Stronger filtering excludes more extreme values, which can produce a tighter band of expected values but may
    also suppress legitimate spikes. Valid values: MINIMAL - Excludes only the most extreme outliers. MODERATE -
    Excludes a moderate range of outliers. This is the default value. STRICT - Excludes a wider range of outliers, which
    can suppress legitimate spikes."""


class AnomalyDetectorConfigurationDict(TypedDict):
    excluded_time_ranges: NotRequired[list[RangeDict]]
    metric_timezone: NotRequired[str]
    adaptation_speed: NotRequired[AdaptationSpeedOrStr]
    outlier_filtering_strength: NotRequired[OutlierFilteringStrengthOrStr]
