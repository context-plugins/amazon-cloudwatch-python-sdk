from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auditor_result import AuditorResult, AuditorResultDict
from .dependency_graph import DependencyGraph, DependencyGraphDict
from .metric_graph import MetricGraph, MetricGraphDict


class AuditFinding(SdkBaseModel):
    key_attributes: dict[str, str] = Field(alias="KeyAttributes")
    """The key attributes that identify the service or entity this audit finding relates to. This is a string-to-string
    map that includes fields like Type, Name, and Environment."""

    auditor_results: Optional[list[AuditorResult]] = Field(default=UNSET, alias="AuditorResults")
    """An array of auditor results that contain the specific findings, descriptions, and severity levels identified by
    different auditing algorithms."""

    operation: Optional[str] = Field(default=UNSET, alias="Operation")
    """The name of the operation associated with this audit finding, if the finding is specific to a particular service
    operation."""

    metric_graph: Optional[MetricGraph] = Field(default=UNSET, alias="MetricGraph")
    dependency_graph: Optional[DependencyGraph] = Field(default=UNSET, alias="DependencyGraph")
    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of audit finding."""


class AuditFindingDict(TypedDict):
    key_attributes: dict[str, str]
    auditor_results: NotRequired[list[AuditorResultDict]]
    operation: NotRequired[str]
    metric_graph: NotRequired[MetricGraphDict]
    dependency_graph: NotRequired[DependencyGraphDict]
    type_: NotRequired[str]
