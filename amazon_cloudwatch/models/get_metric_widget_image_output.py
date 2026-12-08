from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetMetricWidgetImageOutput(SdkBaseModel):
    metric_widget_image: Optional[str] = Field(default=UNSET, alias="MetricWidgetImage")
    """The image of the graph, in the output format specified. The output is base64-encoded."""


class GetMetricWidgetImageOutputDict(TypedDict):
    metric_widget_image: NotRequired[str]
