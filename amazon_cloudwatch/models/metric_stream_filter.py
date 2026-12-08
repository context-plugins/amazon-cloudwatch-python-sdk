from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricStreamFilter(SdkBaseModel):
    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The name of the metric namespace for this filter. The namespace can contain only ASCII printable characters
    (ASCII range 32 through 126). It must contain at least one non-whitespace character."""

    metric_names: Optional[list[str]] = Field(default=UNSET, alias="MetricNames")
    """The names of the metrics to either include or exclude from the metric stream. If you omit this parameter, all
    metrics in the namespace are included or excluded, depending on whether this filter is specified as an exclude
    filter or an include filter. Each metric name can contain only ASCII printable characters (ASCII range 32 through
    126). Each metric name must contain at least one non-whitespace character."""


class MetricStreamFilterDict(TypedDict):
    namespace: NotRequired[str]
    metric_names: NotRequired[list[str]]
