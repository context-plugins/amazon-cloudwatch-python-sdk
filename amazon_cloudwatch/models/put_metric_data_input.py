from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entity_metric_data import EntityMetricData, EntityMetricDataDict
from .metric_datum import MetricDatum, MetricDatumDict


class PutMetricDataInput(SdkBaseModel):
    namespace: str = Field(alias="Namespace")
    """The namespace for the metric data. You can use ASCII characters for the namespace, except for control characters
    which are not supported. To avoid conflicts with Amazon Web Services service namespaces, you should not specify a
    namespace that begins with AWS/"""

    metric_data: Optional[list[MetricDatum]] = Field(default=UNSET, alias="MetricData")
    """The data for the metrics. Use this parameter if your metrics do not contain associated entities. The array can
    include no more than 1000 metrics per call. The limit of metrics allowed, 1000, is the sum of both EntityMetricData
    and MetricData metrics."""

    entity_metric_data: Optional[list[EntityMetricData]] = Field(default=UNSET, alias="EntityMetricData")
    """Data for metrics that contain associated entity information. You can include up to two EntityMetricData objects,
    each of which can contain a single Entity and associated metrics. The limit of metrics allowed, 1000, is the sum of
    both EntityMetricData and MetricData metrics."""

    strict_entity_validation: Optional[bool] = Field(default=UNSET, alias="StrictEntityValidation")
    """Whether to accept valid metric data when an invalid entity is sent. When set to true: Any validation error (for
    entity or metric data) will fail the entire request, and no data will be ingested. The failed operation will return
    a 400 result with the error. When set to false: Validation errors in the entity will not associate the metric with
    the entity, but the metric data will still be accepted and ingested. Validation errors in the metric data will fail
    the entire request, and no data will be ingested. In the case of an invalid entity, the operation will return a 200
    status, but an additional"""


class PutMetricDataInputDict(TypedDict):
    namespace: str
    metric_data: NotRequired[list[MetricDatumDict]]
    entity_metric_data: NotRequired[list[EntityMetricDataDict]]
    strict_entity_validation: NotRequired[bool]
