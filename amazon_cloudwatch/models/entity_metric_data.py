from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entity import Entity, EntityDict
from .metric_datum import MetricDatum, MetricDatumDict


class EntityMetricData(SdkBaseModel):
    entity: Optional[Entity] = Field(default=UNSET, alias="Entity")
    metric_data: Optional[list[MetricDatum]] = Field(default=UNSET, alias="MetricData")
    """The metric data."""


class EntityMetricDataDict(TypedDict):
    entity: NotRequired[EntityDict]
    metric_data: NotRequired[list[MetricDatumDict]]
