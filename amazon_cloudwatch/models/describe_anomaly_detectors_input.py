from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dimension import Dimension, DimensionDict
from .enums.anomaly_detector_type import AnomalyDetectorTypeOrStr


class DescribeAnomalyDetectorsInput(SdkBaseModel):
    anomaly_detector_ids: Optional[list[str]] = Field(default=UNSET, alias="AnomalyDetectorIds")
    """Specifies the unique identifiers of the anomaly detectors to describe. You can specify up to 50 identifiers. If
    you specify this parameter, you cannot also specify the Namespace, MetricName, Dimensions, or AnomalyDetectorTypes
    metric filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Use the token returned by the previous operation to request the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in one operation. The maximum value that you can specify is 100. To
    retrieve the remaining results, make another call with the returned NextToken value."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """Limits the results to only the anomaly detection models that are associated with the specified namespace."""

    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """Limits the results to only the anomaly detection models that are associated with the specified metric name. If
    there are multiple metrics with this name in different namespaces that have anomaly detection models, they're all
    returned."""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """Limits the results to only the anomaly detection models that are associated with the specified metric dimensions.
    If there are multiple metrics that have these dimensions and have anomaly detection models associated, they're all
    returned."""

    anomaly_detector_types: Optional[list[AnomalyDetectorTypeOrStr]] = Field(
        default=UNSET, alias="AnomalyDetectorTypes"
    )
    """The anomaly detector types to request when using DescribeAnomalyDetectorsInput. If empty, defaults to
    SINGLE_METRIC."""


class DescribeAnomalyDetectorsInputDict(TypedDict):
    anomaly_detector_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    namespace: NotRequired[str]
    metric_name: NotRequired[str]
    dimensions: NotRequired[list[DimensionDict]]
    anomaly_detector_types: NotRequired[list[AnomalyDetectorTypeOrStr]]
