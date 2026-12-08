from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .metric_reference import MetricReference, MetricReferenceDict


class ServiceOperation(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the operation, discovered by Application Signals."""

    metric_references: list[MetricReference] = Field(alias="MetricReferences")
    """An array of structures that each contain information about one metric associated with this service operation that
    was discovered by Application Signals."""


class ServiceOperationDict(TypedDict):
    name: str
    metric_references: list[MetricReferenceDict]
