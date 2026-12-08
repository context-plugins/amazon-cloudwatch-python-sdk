from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricDefinition(SdkBaseModel):
    metric_definition_id: str = Field(alias="MetricDefinitionId")
    """The ID of this metric definition."""

    name: str = Field(alias="Name")
    """The name of the metric that is defined in this structure."""

    value_key: Optional[str] = Field(default=UNSET, alias="ValueKey")
    """The field within the event object that the metric value is sourced from."""

    unit_label: Optional[str] = Field(default=UNSET, alias="UnitLabel")
    """Use this field only if you are sending this metric to CloudWatch. It defines the CloudWatch metric unit that this
    metric is measured in."""

    dimension_keys: Optional[dict[str, str]] = Field(default=UNSET, alias="DimensionKeys")
    """This field is a map of field paths to dimension names. It defines the dimensions to associate with this metric in
    CloudWatch The value of this field is used only if the metric destination is CloudWatch. If the metric destination
    is Evidently, the value of DimensionKeys is ignored."""

    event_pattern: Optional[str] = Field(default=UNSET, alias="EventPattern")
    """The pattern that defines the metric. RUM checks events that happen in a user's session against the pattern, and
    events that match the pattern are sent to the metric destination. If the metrics destination is CloudWatch and the
    event also matches a value in DimensionKeys, then the metric is published with the specified dimensions."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """If this metric definition is for a custom metric instead of an extended metric, this field displays the metric
    namespace that the custom metric is published to."""


class MetricDefinitionDict(TypedDict):
    metric_definition_id: str
    name: str
    value_key: NotRequired[str]
    unit_label: NotRequired[str]
    dimension_keys: NotRequired[dict[str, str]]
    event_pattern: NotRequired[str]
    namespace: NotRequired[str]
