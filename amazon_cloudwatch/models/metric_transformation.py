from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unit_amazon_cloud_watch_metric_filter_api import UnitAmazonCloudWatchMetricFilterApiOrStr


class MetricTransformation(SdkBaseModel):
    metric_name: str = Field(alias="metricName")
    """The name of the CloudWatch metric."""

    metric_namespace: str = Field(alias="metricNamespace")
    """A custom namespace to contain your metric in CloudWatch. Use namespaces to group together metrics that are
    similar. For more information, see Namespaces."""

    metric_value: str = Field(alias="metricValue")
    """The value to publish to the CloudWatch metric when a filter pattern matches a log event."""

    default_value: Optional[float] = Field(default=UNSET, alias="defaultValue")
    """(Optional) The value to emit when a filter pattern does not match a log event. This value can be null."""

    dimensions: Optional[dict[str, str]] = UNSET
    """The fields to use as dimensions for the metric. One metric filter can include as many as three dimensions.
    Metrics extracted from log events are charged as custom metrics. To prevent unexpected high charges, do not specify
    high-cardinality fields such as IPAddress or requestID as dimensions. Each different value found for a dimension is
    treated as a separate metric and accrues charges as a separate custom metric. CloudWatch Logs disables a metric
    filter if it generates 1000 different name/value pairs for your specified dimensions within a certain amount of
    time. This helps to prevent accidenta"""

    unit: Optional[UnitAmazonCloudWatchMetricFilterApiOrStr] = UNSET
    """The unit to assign to the metric. If you omit this, the unit is set as None."""


class MetricTransformationDict(TypedDict):
    metric_name: str
    metric_namespace: str
    metric_value: str
    default_value: NotRequired[float]
    dimensions: NotRequired[dict[str, str]]
    unit: NotRequired[UnitAmazonCloudWatchMetricFilterApiOrStr]
